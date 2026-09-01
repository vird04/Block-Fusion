package com.blockfusion.logic

import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.*
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

class PersistenceManager(private val dataStore: DataStore<Preferences>) {

    private val BOARD_KEY = stringPreferencesKey("board")
    private val SCORE_KEY = longPreferencesKey("score")
    private val HIGH_SCORE_KEY = longPreferencesKey("high_score")
    private val PIECES_KEY = stringPreferencesKey("pieces")
    private val HIGH_SCORE_AT_START_KEY = longPreferencesKey("high_score_at_start")
    private val HAS_CELEBRATED_KEY = booleanPreferencesKey("has_celebrated")
    private val HAPTIC_KEY = booleanPreferencesKey("haptic_enabled")
    private val HIGH_CONTRAST_KEY = booleanPreferencesKey("high_contrast_enabled")
    private val SKIN_KEY = stringPreferencesKey("current_skin")

    suspend fun saveGame(board: Array<Array<Cell>>, score: Long, pieces: List<Piece>, highScoreAtStart: Long, hasCelebrated: Boolean) {
        dataStore.edit { prefs ->
            prefs[BOARD_KEY] = serializeBoard(board)
            prefs[SCORE_KEY] = score
            prefs[PIECES_KEY] = serializePieces(pieces)
            prefs[HIGH_SCORE_AT_START_KEY] = highScoreAtStart
            prefs[HAS_CELEBRATED_KEY] = hasCelebrated
        }
    }

    suspend fun saveHighScore(score: Long) {
        dataStore.edit { prefs ->
            val current = prefs[HIGH_SCORE_KEY] ?: 0L
            if (score > current) {
                prefs[HIGH_SCORE_KEY] = score
            }
        }
    }

    suspend fun saveSettings(hapticEnabled: Boolean, skin: SkinType, highContrastEnabled: Boolean) {
        dataStore.edit { prefs ->
            prefs[HAPTIC_KEY] = hapticEnabled
            prefs[HIGH_CONTRAST_KEY] = highContrastEnabled
            prefs[SKIN_KEY] = skin.name
        }
    }

    suspend fun clearSavedGame() {
        dataStore.edit { prefs ->
            prefs.remove(BOARD_KEY)
            prefs.remove(SCORE_KEY)
            prefs.remove(PIECES_KEY)
            prefs.remove(HIGH_SCORE_AT_START_KEY)
            prefs.remove(HAS_CELEBRATED_KEY)
        }
    }

    fun getSettings(): Flow<Triple<Boolean, SkinType, Boolean>> = dataStore.data.map { prefs ->
        val haptic = prefs[HAPTIC_KEY] ?: false
        val highContrast = prefs[HIGH_CONTRAST_KEY] ?: false
        val skinName = prefs[SKIN_KEY] ?: SkinType.CLASSIC.name
        val skin = try { SkinType.valueOf(skinName) } catch (e: Exception) { SkinType.CLASSIC }
        Triple(haptic, skin, highContrast)
    }

    fun getHighScore(): Flow<Long> = dataStore.data.map { it[HIGH_SCORE_KEY] ?: 0L }

    fun getSavedGame(): Flow<GameData> = dataStore.data.map { prefs ->
        val boardStr = prefs[BOARD_KEY]
        val score = prefs[SCORE_KEY] ?: 0L
        val piecesStr = prefs[PIECES_KEY]
        val highScoreAtStart = prefs[HIGH_SCORE_AT_START_KEY] ?: 0L
        val hasCelebrated = prefs[HAS_CELEBRATED_KEY] ?: false
        
        GameData(
            board = boardStr?.let { deserializeBoard(it) },
            score = score,
            pieces = piecesStr?.let { deserializePieces(it) },
            highScoreAtStart = highScoreAtStart,
            hasCelebrated = hasCelebrated
        )
    }

    data class GameData(
        val board: Array<Array<Cell>>?,
        val score: Long,
        val pieces: List<Piece>?,
        val highScoreAtStart: Long,
        val hasCelebrated: Boolean
    )

    private fun serializeBoard(board: Array<Array<Cell>>): String {
        return board.flatten().joinToString(",") { 
            if (it.isOccupied) it.colorIndex.toString() else "-1" 
        }
    }

    private fun deserializeBoard(str: String): Array<Array<Cell>>? {
        try {
            val parts = str.split(",")
            val size = GameConstants.BOARD_SIZE
            if (parts.size != size * size) return null
            
            val board = Array(size) { Array(size) { Cell() } }
            var occupiedCount = 0
            
            parts.forEachIndexed { index, s ->
                val r = index / size
                val c = index % size
                val idx = s.toIntOrNull() ?: -1
                if (idx in 0..10) {
                    board[r][c] = Cell(isOccupied = true, colorIndex = idx)
                    occupiedCount++
                }
            }
            
            if (occupiedCount >= size * size) return null
            
            return board
        } catch (e: Exception) {
            return null
        }
    }

    private fun serializePieces(pieces: List<Piece>): String {
        return pieces.joinToString("|") { piece ->
            val shapeStr = piece.shape.joinToString(";") { "${it.x},${it.y}" }
            "${piece.id}:${shapeStr}:${piece.colorIndex}:${piece.isUsed}"
        }
    }

    private fun deserializePieces(str: String): List<Piece>? {
        try {
            if (str.isEmpty()) return null
            val pieces = str.split("|").map { pStr ->
                val parts = pStr.split(":")
                val id = parts[0].toInt()
                val shape = parts[1].split(";").map {
                    val coords = it.split(",")
                    Offset(coords[0].toInt(), coords[1].toInt())
                }
                val colorIdx = parts[2].toInt()
                val isUsed = parts[3].toBoolean()
                if (shape.isEmpty() || colorIdx < 0) return null
                Piece(id, shape, colorIdx, isUsed)
            }
            if (pieces.size != 3) return null
            return pieces
        } catch (e: Exception) {
            return null
        }
    }
}
