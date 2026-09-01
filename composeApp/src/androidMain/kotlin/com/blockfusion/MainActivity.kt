package com.blockfusion

import android.content.Intent
import android.net.Uri
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.*
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalView
import androidx.core.view.WindowCompat
import androidx.lifecycle.viewmodel.compose.viewModel
import com.blockfusion.logic.AndroidDataStoreFactory
import com.blockfusion.logic.AndroidHaptics
import com.blockfusion.logic.GameViewModel
import com.blockfusion.ui.theme.BlockFusionTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.P) {
            window.attributes.layoutInDisplayCutoutMode = android.view.WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES
        }
        WindowCompat.setDecorFitsSystemWindows(window, false)
        enableEdgeToEdge(
            statusBarStyle = androidx.activity.SystemBarStyle.dark(android.graphics.Color.TRANSPARENT),
            navigationBarStyle = androidx.activity.SystemBarStyle.dark(android.graphics.Color.TRANSPARENT)
        )
        setContent {
            val context = LocalContext.current
            val viewModel: GameViewModel = viewModel(
                factory = object : androidx.lifecycle.ViewModelProvider.Factory {
                    @Suppress("UNCHECKED_CAST")
                    override fun <T : androidx.lifecycle.ViewModel> create(modelClass: Class<T>): T {
                        return GameViewModel(
                            dataStore = AndroidDataStoreFactory(context).create(),
                            haptics = AndroidHaptics(context)
                        ) as T
                    }
                }
            )
            val state by viewModel.gameState.collectAsState()

            BlockFusionTheme(darkTheme = true) {
                val view = LocalView.current
                if (!view.isInEditMode) {
                    val window = (view.context as android.app.Activity).window
                    val insetsController = WindowCompat.getInsetsController(window, view)
                    window.statusBarColor = android.graphics.Color.TRANSPARENT
                    window.navigationBarColor = android.graphics.Color.TRANSPARENT
                    insetsController.isAppearanceLightStatusBars = false
                    insetsController.isAppearanceLightNavigationBars = false
                }

                // Manejo del gesto de atrás (Android specific)
                BackHandler(enabled = state.isMenuOpen || state.isGameOver || state.isResettingWithRecord || state.isDocumentationOpen || state.isAboutOpen || state.isFeedbackErrorOpen || state.isUrlErrorOpen) {
                    when {
                        state.isUrlErrorOpen -> viewModel.setUrlError(false)
                        state.isFeedbackErrorOpen -> viewModel.setFeedbackError(false)
                        state.isAboutOpen -> viewModel.toggleAbout()
                        state.isDocumentationOpen -> viewModel.toggleDocumentation()
                        state.isMenuOpen -> viewModel.toggleMenu()
                        state.isGameOver -> viewModel.startNewGame()
                        state.isResettingWithRecord -> viewModel.confirmReset()
                    }
                }

                BlockFusionGame(
                    viewModel = viewModel,
                    onSendFeedback = {
                        val intent = Intent(Intent.ACTION_SENDTO).apply {
                            data = Uri.parse("mailto:victorigorrubiodominguez@gmail.com")
                            putExtra(Intent.EXTRA_SUBJECT, "Support / Feedback: Block Fusion")
                        }
                        try {
                            startActivity(intent)
                        } catch (_: Exception) {
                            viewModel.setFeedbackError(true)
                        }
                    },
                    onOpenGitHub = {
                        val intent = Intent(Intent.ACTION_VIEW, Uri.parse("https://github.com/vird04/Block-Fusion"))
                        try {
                            startActivity(intent)
                        } catch (_: Exception) {
                            viewModel.setUrlError(true)
                        }
                    }
                )
            }
        }
    }
}
