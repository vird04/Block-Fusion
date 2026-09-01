#!/usr/bin/env python3
import json
import os
import plistlib
from pathlib import Path

def create_pbxproj():
    """Create a properly configured Xcode project for KMP"""
    
    pbxproj_content = """// !$*UTF8*$!
{
	archiveVersion = 1;
	classes = {
	};
	objectVersion = 56;
	objects = {

/* BEGIN PBXBuildFile section */
		D7A1E1B92B5F4A8B00C1E1B9 /* iosApp.swift in Sources */ = {isa = PBXBuildFile; fileRef = D7A1E1B82B5F4A8B00C1E1B9 /* iosApp.swift */; };
		D7A1E1BB2B5F4A8B00C1E1B9 /* ContentView.swift in Sources */ = {isa = PBXBuildFile; fileRef = D7A1E1BA2B5F4A8B00C1E1B9 /* ContentView.swift */; };
		D7A1E1BD2B5F4A8B00C1E1B9 /* Assets.xcassets in Resources */ = {isa = PBXBuildFile; fileRef = D7A1E1BC2B5F4A8B00C1E1B9 /* Assets.xcassets */; };
		D7A1E1C42B5F4A8B00C1E1B9 /* ComposeApp.framework in Frameworks */ = {isa = PBXBuildFile; fileRef = D7A1E1C42B5F4A8B00C1E1B9 /* ComposeApp.framework */; };
/* END PBXBuildFile section */

/* BEGIN PBXFileReference section */
		D7A1E1B52B5F4A8B00C1E1B9 /* iosApp.app */ = {isa = PBXFileReference; includeInIndex = 0; baseName = iosApp.app; path = iosApp.app; sourceTree = BUILT_PRODUCTS_DIR; };
		D7A1E1B82B5F4A8B00C1E1B9 /* iosApp.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = iosApp.swift; sourceTree = "<group>"; };
		D7A1E1BA2B5F4A8B00C1E1B9 /* ContentView.swift */ = {isa = PBXFileReference; lastKnownFileType = sourcecode.swift; path = ContentView.swift; sourceTree = "<group>"; };
		D7A1E1BC2B5F4A8B00C1E1B9 /* Assets.xcassets */ = {isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Assets.xcassets; sourceTree = "<group>"; };
		D7A1E1C42B5F4A8B00C1E1B9 /* ComposeApp.framework */ = {isa = PBXFileReference; lastKnownFileType = wrapper.framework; path = ComposeApp.framework; sourceTree = "<group>"; };
/* END PBXFileReference section */

/* BEGIN PBXFrameworksBuildPhase section */
		D7A1E1B22B5F4A8B00C1E1B9 /* Frameworks */ = {
			isa = PBXFrameworksBuildPhase;
			buildActionMask = 2147483647;
			files = (
				D7A1E1C42B5F4A8B00C1E1B9 /* ComposeApp.framework in Frameworks */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* END PBXFrameworksBuildPhase section */

/* BEGIN PBXGroup section */
		D7A1E1AC2B5F4A8B00C1E1B9 = {
			isa = PBXGroup;
			children = (
				D7A1E1B72B5F4A8B00C1E1B9 /* iosApp */,
				D7A1E1B62B5F4A8B00C1E1B9 /* Products */,
				D7A1E1C42B5F4A8B00C1E1B9 /* ComposeApp.framework */,
			);
			sourceTree = "<group>";
		};
		D7A1E1B62B5F4A8B00C1E1B9 /* Products */ = {
			isa = PBXGroup;
			children = (
				D7A1E1B52B5F4A8B00C1E1B9 /* iosApp.app */,
			);
			name = Products;
			sourceTree = "<group>";
		};
		D7A1E1B72B5F4A8B00C1E1B9 /* iosApp */ = {
			isa = PBXGroup;
			children = (
				D7A1E1B82B5F4A8B00C1E1B9 /* iosApp.swift */,
				D7A1E1BA2B5F4A8B00C1E1B9 /* ContentView.swift */,
				D7A1E1BC2B5F4A8B00C1E1B9 /* Assets.xcassets */,
			);
			path = iosApp;
			sourceTree = "<group>";
		};
/* END PBXGroup section */

/* BEGIN PBXNativeTarget section */
		D7A1E1B42B5F4A8B00C1E1B9 /* iosApp */ = {
			isa = PBXNativeTarget;
			buildConfigurationList = D7A1E1C02B5F4A8B00C1E1B9 /* Build configuration list for PBXNativeTarget "iosApp" */;
			buildPhases = (
				D7A1E1B12B5F4A8B00C1E1B9 /* Sources */,
				D7A1E1B22B5F4A8B00C1E1B9 /* Frameworks */,
				D7A1E1B32B5F4A8B00C1E1B9 /* Resources */,
				D7A1E1C32B5F4A8B00C1E1B9 /* ShellScript */,
			);
			buildRules = (
			);
			dependencies = (
			);
			name = iosApp;
			productName = iosApp;
			productReference = D7A1E1B52B5F4A8B00C1E1B9 /* iosApp.app */;
			productType = "com.apple.product-type.application";
		};
/* END PBXNativeTarget section */

/* BEGIN PBXProject section */
		D7A1E1AD2B5F4A8B00C1E1B9 /* Project object */ = {
			isa = PBXProject;
			attributes = {
				BuildIndependentTargetsInParallel = 1;
				LastSwiftUpdateCheck = 1500;
				LastUpgradeCheck = 1500;
				TargetAttributes = {
					D7A1E1B42B5F4A8B00C1E1B9 = {
						CreatedOnToolsVersion = 15.0;
					};
				};
			};
			buildConfigurationList = D7A1E1B02B5F4A8B00C1E1B9 /* Build configuration list for PBXProject "iosApp" */;
			compatibilityVersion = "Xcode 14.0";
			developmentRegion = en;
			hasScannedForEncodings = 0;
			knownRegions = (
				en,
				Base,
			);
			mainGroup = D7A1E1AC2B5F4A8B00C1E1B9;
			productRefGroup = D7A1E1B62B5F4A8B00C1E1B9 /* Products */;
			projectDirPath = "";
			projectRoot = "";
			targets = (
				D7A1E1B42B5F4A8B00C1E1B9 /* iosApp */,
			);
		};
/* END PBXProject section */

/* BEGIN PBXResourcesBuildPhase section */
		D7A1E1B32B5F4A8B00C1E1B9 /* Resources */ = {
			isa = PBXResourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				D7A1E1BD2B5F4A8B00C1E1B9 /* Assets.xcassets in Resources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* END PBXResourcesBuildPhase section */

/* BEGIN PBXShellScriptBuildPhase section */
		D7A1E1C32B5F4A8B00C1E1B9 /* ShellScript */ = {
			isa = PBXShellScriptBuildPhase;
			buildActionMask = 2147483647;
			files = (
			);
			inputFileListPaths = (
			);
			inputPaths = (
			);
			name = ShellScript;
			outputFileListPaths = (
			);
			outputPaths = (
			);
			runOnlyForDeploymentPostprocessing = 0;
			shellPath = /bin/sh;
			shellScript = "cd \\"$SRCROOT/..\\"\n./gradlew :composeApp:embedAndSignAppleFrameworkForXcode\n";
		};
/* END PBXShellScriptBuildPhase section */

/* BEGIN PBXSourcesBuildPhase section */
		D7A1E1B12B5F4A8B00C1E1B9 /* Sources */ = {
			isa = PBXSourcesBuildPhase;
			buildActionMask = 2147483647;
			files = (
				D7A1E1B92B5F4A8B00C1E1B9 /* iosApp.swift in Sources */,
				D7A1E1BB2B5F4A8B00C1E1B9 /* ContentView.swift in Sources */,
			);
			runOnlyForDeploymentPostprocessing = 0;
		};
/* END PBXSourcesBuildPhase section */

/* BEGIN XCBuildConfiguration section */
		D7A1E1BE2B5F4A8B00C1E1B9 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ALWAYS_SEARCH_USER_PATHS = NO;
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CLANG_ANALYZER_NONNULL = YES;
				CLANG_ANALYZER_NUMBER_OBJECT_CONVERSION = YES_AGGRESSIVE;
				CLANG_CXX_LANGUAGE_STANDARD = "gnu++20";
				CLANG_ENABLE_MODULES = YES;
				CLANG_ENABLE_OBJC_ARC = YES;
				CLANG_ENABLE_OBJC_WEAK = YES;
				CLANG_WARN_BLOCK_CAPTURE_AUTORELEASING = YES;
				CLANG_WARN_BOOL_CONVERSION = YES;
				CLANG_WARN_COMMA = YES;
				CLANG_WARN_CONSTANT_CONVERSION = YES;
				CLANG_WARN_DEPRECATED_OBJC_IMPLEMENTATIONS = YES;
				CLANG_WARN_DIRECT_OBJC_ISA_USAGE = YES_ERROR;
				CLANG_WARN_DOCUMENTATION_COMMENTS = YES;
				CLANG_WARN_EMPTY_BODY = YES;
				CLANG_WARN_ENUM_CONVERSION = YES;
				CLANG_WARN_INFINITE_RECURSION = YES;
				CLANG_WARN_INT_CONVERSION = YES;
				CLANG_WARN_NON_LITERAL_NULL_CONVERSION = YES;
				CLANG_WARN_OBJC_IMPLICIT_RETAIN_SELF = YES;
				CLANG_WARN_OBJC_LITERAL_CONVERSION = YES;
				CLANG_WARN_OBJC_ROOT_CLASS = YES_ERROR;
				CLANG_WARN_QUOTED_INCLUDE_IN_FRAMEWORK_HEADER = YES;
				CLANG_WARN_RANGE_LOOP_ANALYSIS = YES;
				CLANG_WARN_STRICT_PROTOTYPES = YES;
				CLANG_WARN_SUSPICIOUS_MOVE = YES;
				CLANG_WARN_UNGUARDED_AVAILABILITY = YES_AGGRESSIVE;
				CLANG_WARN_UNREACHABLE_CODE = YES;
				CLANG_WARN__DUPLICATE_METHOD_MATCH = YES;
				COPY_PHASE_STRIP = NO;
				DEBUG_INFORMATION_FORMAT = dwarf;
				ENABLE_STRICT_OBJC_MSGSEND = YES;
				ENABLE_TESTABILITY = YES;
				ENABLE_USER_SCRIPT_SANDBOXING = NO;
				FRAMEWORK_SEARCH_PATHS = "$(inherited)";
				GCC_C_LANGUAGE_STANDARD = gnu17;
				GCC_DYNAMIC_NO_PIC = NO;
				GCC_NO_COMMON_BLOCKS = YES;
				GCC_OPTIMIZATION_LEVEL = 0;
				GCC_PREPROCESSOR_DEFINITIONS = (
					"DEBUG=1",
					"$(inherited)",
				);
				GCC_WARN_64_TO_32_BIT_CONVERSION = YES;
				GCC_WARN_ABOUT_RETURN_TYPE = YES_ERROR;
				GCC_WARN_UNDECLARED_SELECTOR = YES;
				GCC_WARN_UNINITIALIZED_AUTOS = YES_AGGRESSIVE;
				GCC_WARN_UNUSED_FUNCTION = YES;
				GCC_WARN_UNUSED_VARIABLE = YES;
				IPHONEOS_DEPLOYMENT_TARGET = 17.0;
				MTL_ENABLE_DEBUG_INFO = INCLUDE_SOURCE;
				MTL_FAST_MATH = YES;
				ONLY_ACTIVE_ARCH = YES;
				SDKROOT = iphoneos;
				SWIFT_ACTIVE_COMPILATION_CONDITIONS = "DEBUG $(inherited)";
				SWIFT_OPTIMIZATION_LEVEL = "-Onone";
			};
			name = Debug;
		};
		D7A1E1BF2B5F4A8B00C1E1B9 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ALWAYS_SEARCH_USER_PATHS = NO;
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				CLANG_ANALYZER_NONNULL = YES;
				CLANG_ANALYZER_NUMBER_OBJECT_CONVERSION = YES_AGGRESSIVE;
				CLANG_CXX_LANGUAGE_STANDARD = "gnu++20";
				CLANG_ENABLE_MODULES = YES;
				CLANG_ENABLE_OBJC_ARC = YES;
				CLANG_ENABLE_OBJC_WEAK = YES;
				CLANG_WARN_BLOCK_CAPTURE_AUTORELEASING = YES;
				CLANG_WARN_BOOL_CONVERSION = YES;
				CLANG_WARN_COMMA = YES;
				CLANG_WARN_CONSTANT_CONVERSION = YES;
				CLANG_WARN_DEPRECATED_OBJC_IMPLEMENTATIONS = YES;
				CLANG_WARN_DIRECT_OBJC_ISA_USAGE = YES_ERROR;
				CLANG_WARN_DOCUMENTATION_COMMENTS = YES;
				CLANG_WARN_EMPTY_BODY = YES;
				CLANG_WARN_ENUM_CONVERSION = YES;
				CLANG_WARN_INFINITE_RECURSION = YES;
				CLANG_WARN_INT_CONVERSION = YES;
				CLANG_WARN_NON_LITERAL_NULL_CONVERSION = YES;
				CLANG_WARN_OBJC_IMPLICIT_RETAIN_SELF = YES;
				CLANG_WARN_OBJC_LITERAL_CONVERSION = YES;
				CLANG_WARN_OBJC_ROOT_CLASS = YES_ERROR;
				CLANG_WARN_QUOTED_INCLUDE_IN_FRAMEWORK_HEADER = YES;
				CLANG_WARN_RANGE_LOOP_ANALYSIS = YES;
				CLANG_WARN_STRICT_PROTOTYPES = YES;
				CLANG_WARN_SUSPICIOUS_MOVE = YES;
				CLANG_WARN_UNGUARDED_AVAILABILITY = YES_AGGRESSIVE;
				CLANG_WARN_UNREACHABLE_CODE = YES;
				CLANG_WARN__DUPLICATE_METHOD_MATCH = YES;
				COPY_PHASE_STRIP = NO;
				DEBUG_INFORMATION_FORMAT = "dwarf-with-dsym";
				ENABLE_NS_ASSERTIONS = NO;
				ENABLE_STRICT_OBJC_MSGSEND = YES;
				ENABLE_USER_SCRIPT_SANDBOXING = NO;
				FRAMEWORK_SEARCH_PATHS = "$(inherited)";
				GCC_C_LANGUAGE_STANDARD = gnu17;
				GCC_NO_COMMON_BLOCKS = YES;
				GCC_WARN_64_TO_32_BIT_CONVERSION = YES;
				GCC_WARN_ABOUT_RETURN_TYPE = YES_ERROR;
				GCC_WARN_UNDECLARED_SELECTOR = YES;
				GCC_WARN_UNINITIALIZED_AUTOS = YES_AGGRESSIVE;
				GCC_WARN_UNUSED_FUNCTION = YES;
				GCC_WARN_UNUSED_VARIABLE = YES;
				IPHONEOS_DEPLOYMENT_TARGET = 17.0;
				MTL_ENABLE_DEBUG_INFO = NO;
				MTL_FAST_MATH = YES;
				SDKROOT = iphoneos;
				SWIFT_COMPILATION_MODE = wholemodule;
				SWIFT_OPTIMIZATION_LEVEL = "-O";
				VALIDATE_PRODUCT = YES;
			};
			name = Release;
		};
		D7A1E1C12B5F4A8B00C1E1B9 /* Debug */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				ENABLE_PREVIEWS = YES;
				FRAMEWORK_SEARCH_PATHS = (
					"$(inherited)",
					"$(PROJECT_DIR)/../composeApp/build/xcode-frameworks/$(CONFIGURATION)/$(SDK_NAME)",
				);
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_KEY_UIApplicationSceneManifest_Generation = YES;
				INFOPLIST_KEY_UIApplicationSupportsIndirectInputEvents = YES;
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad = "UIInterfaceOrientationPortrait";
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPhone = "UIInterfaceOrientationPortrait";
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 1.0;
				PRODUCT_BUNDLE_IDENTIFIER = com.blockfusion.iosApp;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
			};
			name = Debug;
		};
		D7A1E1C22B5F4A8B00C1E1B9 /* Release */ = {
			isa = XCBuildConfiguration;
			buildSettings = {
				ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;
				ASSETCATALOG_COMPILER_GLOBAL_ACCENT_COLOR_NAME = AccentColor;
				ENABLE_PREVIEWS = YES;
				FRAMEWORK_SEARCH_PATHS = (
					"$(inherited)",
					"$(PROJECT_DIR)/../composeApp/build/xcode-frameworks/$(CONFIGURATION)/$(SDK_NAME)",
				);
				GENERATE_INFOPLIST_FILE = YES;
				INFOPLIST_KEY_UIApplicationSceneManifest_Generation = YES;
				INFOPLIST_KEY_UIApplicationSupportsIndirectInputEvents = YES;
				INFOPLIST_KEY_UILaunchScreen_Generation = YES;
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPad = "UIInterfaceOrientationPortrait";
				INFOPLIST_KEY_UISupportedInterfaceOrientations_iPhone = "UIInterfaceOrientationPortrait";
				LD_RUNPATH_SEARCH_PATHS = (
					"$(inherited)",
					"@executable_path/Frameworks",
				);
				MARKETING_VERSION = 1.0;
				PRODUCT_BUNDLE_IDENTIFIER = com.blockfusion.iosApp;
				PRODUCT_NAME = "$(TARGET_NAME)";
				SWIFT_EMIT_LOC_STRINGS = YES;
				SWIFT_VERSION = 5.0;
				TARGETED_DEVICE_FAMILY = "1,2";
			};
			name = Release;
		};
	};
	rootObject = D7A1E1AD2B5F4A8B00C1E1B9 /* Project object */;
}
"""
    
    return pbxproj_content

# Create the pbxproj directory
pbxproj_dir = Path("/Users/Propietario/Documents/BlockFusion/iosApp/iosApp.xcodeproj")
pbxproj_dir.mkdir(parents=True, exist_ok=True)

# Write pbxproj file
pbxproj_file = pbxproj_dir / "project.pbxproj"
pbxproj_file.write_text(create_pbxproj())

print(f"Created {pbxproj_file}")
