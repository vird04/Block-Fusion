package com.blockfusion.logic

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.preferencesDataStore

private val Context.dataStore by preferencesDataStore(name = "game_prefs")

class AndroidDataStoreFactory(private val context: Context) : DataStoreFactory {
    override fun create(): DataStore<Preferences> = context.dataStore
}
