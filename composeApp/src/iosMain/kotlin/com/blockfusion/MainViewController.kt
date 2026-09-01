package com.blockfusion

import androidx.compose.ui.window.ComposeUIViewController
import com.blockfusion.logic.GameViewModel
import androidx.lifecycle.viewmodel.compose.viewModel
import com.blockfusion.logic.IOSDataStoreFactory
import com.blockfusion.logic.IOSHaptics
import com.blockfusion.ui.theme.BlockFusionTheme
import platform.Foundation.NSURL
import platform.UIKit.UIApplication

fun MainViewController() = ComposeUIViewController {
    val viewModel: GameViewModel = viewModel(
        factory = object : androidx.lifecycle.ViewModelProvider.Factory {
            @Suppress("UNCHECKED_CAST")
            override fun <T : androidx.lifecycle.ViewModel> create(modelClass: kotlin.reflect.KClass<T>, extras: androidx.lifecycle.viewmodel.CreationExtras): T {
                return GameViewModel(
                    dataStore = IOSDataStoreFactory().create(),
                    haptics = IOSHaptics()
                ) as T
            }
        }
    )
    BlockFusionTheme(darkTheme = true) {
        BlockFusionGame(
            viewModel = viewModel,
            onSendFeedback = {
                val url = NSURL(string = "mailto:victorigorrubiodominguez@gmail.com?subject=Support%20/%20Feedback:%20Block%20Fusion")
                if (UIApplication.sharedApplication.canOpenURL(url)) {
                    UIApplication.sharedApplication.openURL(url)
                } else {
                    viewModel.setFeedbackError(true)
                }
            },
            onOpenGitHub = {
                val url = NSURL(string = "https://github.com/vird04/Block-Fusion")
                UIApplication.sharedApplication.openURL(url)
            }
        )
    }
}
