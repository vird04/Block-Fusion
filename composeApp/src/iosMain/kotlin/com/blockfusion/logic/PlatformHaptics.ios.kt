package com.blockfusion.logic

import platform.UIKit.UIImpactFeedbackGenerator
import platform.UIKit.UIImpactFeedbackStyle

class IOSHaptics : PlatformHaptics {
    override fun triggerHaptic(isStrong: Boolean) {
        val style = if (isStrong) UIImpactFeedbackStyle.UIImpactFeedbackStyleHeavy else UIImpactFeedbackStyle.UIImpactFeedbackStyleMedium
        val generator = UIImpactFeedbackGenerator(style)
        generator.prepare()
        generator.impactOccurred()
    }
}
