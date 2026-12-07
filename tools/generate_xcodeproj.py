#!/usr/bin/env python3
"""Generate IOS8Paper.xcodeproj/project.pbxproj.

Produces a hand-authored but valid Xcode project for the IOS8 Paper base app
(Objective-C + Swift bridge). Re-run this whenever source files are added or
removed so the project stays in sync with the file tree.
"""
import os
import uuid

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECT_DIR = os.path.join(REPO_ROOT, "IOS8Paper.xcodeproj")
PBX_PATH = os.path.join(PROJECT_DIR, "project.pbxproj")


def mid(seed):
    h = uuid.uuid5(uuid.NAMESPACE_DNS, "ios8paper." + seed).hex
    return ("A" + h)[:24]


# Identity map -------------------------------------------------------------
appdelegate_h = mid("AppDelegate.h")
appdelegate_m = mid("AppDelegate.m")
viewcontroller_h = mid("ViewController.h")
viewcontroller_m = mid("ViewController.m")
bridging_h = mid("BridgingHeader.h")
paper_vc = mid("PaperViewController.swift")
paper_theme = mid("PaperTheme.swift")
images = mid("Images.xcassets")
infoplist = mid("Info.plist")
app_product = mid("IOS8Paper.app")

uikit = mid("UIKit.framework")
foundation = mid("Foundation.framework")
coregraphics = mid("CoreGraphics.framework")

bf_appdelegate_m = mid("BF.AppDelegate.m")
bf_viewcontroller_m = mid("BF.ViewController.m")
bf_paper_vc = mid("BF.PaperViewController.swift")
bf_paper_theme = mid("BF.PaperTheme.swift")
bf_images = mid("BF.Images.xcassets")
bf_foundation = mid("BF.Foundation")
bf_uikit = mid("BF.UIKit")
bf_coregraphics = mid("BF.CoreGraphics")

grp_root = mid("Group.Root")
grp_ios8paper = mid("Group.IOS8Paper")
grp_paper = mid("Group.Paper")
grp_supporting = mid("Group.Supporting")
grp_frameworks = mid("Group.Frameworks")
grp_products = mid("Group.Products")

target = mid("NativeTarget")
project = mid("Project")
cfg_proj_debug = mid("Cfg.Proj.Debug")
cfg_proj_release = mid("Cfg.Proj.Release")
cfg_tgt_debug = mid("Cfg.Tgt.Debug")
cfg_tgt_release = mid("Cfg.Tgt.Release")
cfglist_proj = mid("CfgList.Proj")
cfglist_tgt = mid("CfgList.Tgt")
phase_sources = mid("Phase.Sources")
phase_frameworks = mid("Phase.Frameworks")
phase_resources = mid("Phase.Resources")

lines = []


def line(s=""):
    lines.append(s)


line("// !$*UTF8*$!")
line("{")
line("\tarchiveVersion = 1;")
line("\tclasses = {")
line("\t};")
line("\tobjectVersion = 56;")
line("\tobjects = {")
line("")
line("/* Begin PBXBuildFile section */")
line("\t\t" + bf_appdelegate_m + " /* AppDelegate.m in Sources */ = {isa = PBXBuildFile; fileRef = " + appdelegate_m + " /* AppDelegate.m */; };")
line("\t\t" + bf_viewcontroller_m + " /* ViewController.m in Sources */ = {isa = PBXBuildFile; fileRef = " + viewcontroller_m + " /* ViewController.m */; };")
line("\t\t" + bf_paper_vc + " /* PaperViewController.swift in Sources */ = {isa = PBXBuildFile; fileRef = " + paper_vc + " /* PaperViewController.swift */; };")
line("\t\t" + bf_paper_theme + " /* PaperTheme.swift in Sources */ = {isa = PBXBuildFile; fileRef = " + paper_theme + " /* PaperTheme.swift */; };")
line("\t\t" + bf_images + " /* Images.xcassets in Resources */ = {isa = PBXBuildFile; fileRef = " + images + " /* Images.xcassets */; };")
line("\t\t" + bf_foundation + " /* Foundation.framework in Frameworks */ = {isa = PBXBuildFile; fileRef = " + foundation + " /* Foundation.framework */; };")
line("\t\t" + bf_uikit + " /* UIKit.framework in Frameworks */ = {isa = PBXBuildFile; fileRef = " + uikit + " /* UIKit.framework */; };")
line("\t\t" + bf_coregraphics + " /* CoreGraphics.framework in Frameworks */ = {isa = PBXBuildFile; fileRef = " + coregraphics + " /* CoreGraphics.framework */; };")
line("/* End PBXBuildFile section */")
line("")
line("/* Begin PBXFileReference section */")
line("\t\t" + appdelegate_h + " /* AppDelegate.h */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.c.h; path = AppDelegate.h; sourceTree = \"<group>\"; };")
line("\t\t" + appdelegate_m + " /* AppDelegate.m */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.c.objc; path = AppDelegate.m; sourceTree = \"<group>\"; };")
line("\t\t" + viewcontroller_h + " /* ViewController.h */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.c.h; path = ViewController.h; sourceTree = \"<group>\"; };")
line("\t\t" + viewcontroller_m + " /* ViewController.m */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.c.objc; path = ViewController.m; sourceTree = \"<group>\"; };")
line("\t\t" + bridging_h + " /* IOS8Paper-Bridging-Header.h */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.c.h; path = IOS8Paper-Bridging-Header.h; sourceTree = \"<group>\"; };")
line("\t\t" + paper_vc + " /* PaperViewController.swift */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.swift; path = PaperViewController.swift; sourceTree = \"<group>\"; };")
line("\t\t" + paper_theme + " /* PaperTheme.swift */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = sourcecode.swift; path = PaperTheme.swift; sourceTree = \"<group>\"; };")
line("\t\t" + images + " /* Images.xcassets */ = {isa = PBXFileReference; lastKnownFileType = folder.assetcatalog; path = Images.xcassets; sourceTree = \"<group>\"; };")
line("\t\t" + infoplist + " /* Info.plist */ = {isa = PBXFileReference; fileEncoding = 4; lastKnownFileType = text.plist.xml; path = Info.plist; sourceTree = \"<group>\"; };")
line("\t\t" + app_product + " /* IOS8Paper.app */ = {isa = PBXFileReference; explicitFileType = wrapper.application; includeInIndex = 0; path = IOS8Paper.app; sourceTree = BUILT_PRODUCTS_DIR; };")
line("\t\t" + foundation + " /* Foundation.framework */ = {isa = PBXFileReference; lastKnownFileType = wrapper.framework; name = Foundation.framework; path = System/Library/Frameworks/Foundation.framework; sourceTree = SDKROOT; };")
line("\t\t" + uikit + " /* UIKit.framework */ = {isa = PBXFileReference; lastKnownFileType = wrapper.framework; name = UIKit.framework; path = System/Library/Frameworks/UIKit.framework; sourceTree = SDKROOT; };")
line("\t\t" + coregraphics + " /* CoreGraphics.framework */ = {isa = PBXFileReference; lastKnownFileType = wrapper.framework; name = CoreGraphics.framework; path = System/Library/Frameworks/CoreGraphics.framework; sourceTree = SDKROOT; };")
line("/* End PBXFileReference section */")
line("")
line("/* Begin PBXFrameworksBuildPhase section */")
line("\t\t" + phase_frameworks + " /* Frameworks */ = {")
line("\t\t\tisa = PBXFrameworksBuildPhase;")
line("\t\t\tbuildActionMask = 2147483647;")
line("\t\t\tfiles = (")
line("\t\t\t\t" + bf_coregraphics + " /* CoreGraphics.framework in Frameworks */,")
line("\t\t\t\t" + bf_foundation + " /* Foundation.framework in Frameworks */,")
line("\t\t\t\t" + bf_uikit + " /* UIKit.framework in Frameworks */,")
line("\t\t\t);")
line("\t\t\trunOnlyForDeploymentPostprocessing = 0;")
line("\t\t};")
line("/* End PBXFrameworksBuildPhase section */")
line("")
line("/* Begin PBXGroup section */")
line("\t\t" + grp_root + " = {")
line("\t\t\tisa = PBXGroup;")
line("\t\t\tchildren = (")
line("\t\t\t\t" + grp_ios8paper + " /* IOS8Paper */,")
line("\t\t\t\t" + grp_frameworks + " /* Frameworks */,")
line("\t\t\t\t" + grp_products + " /* Products */,")
line("\t\t\t);")
line("\t\t\tsourceTree = \"<group>\";")
line("\t\t};")
line("\t\t" + grp_ios8paper + " /* IOS8Paper */ = {")
line("\t\t\tisa = PBXGroup;")
line("\t\t\tchildren = (")
line("\t\t\t\t" + appdelegate_h + " /* AppDelegate.h */,")
line("\t\t\t\t" + appdelegate_m + " /* AppDelegate.m */,")
line("\t\t\t\t" + viewcontroller_h + " /* ViewController.h */,")
line("\t\t\t\t" + viewcontroller_m + " /* ViewController.m */,")
line("\t\t\t\t" + bridging_h + " /* IOS8Paper-Bridging-Header.h */,")
line("\t\t\t\t" + grp_paper + " /* Paper */,")
line("\t\t\t\t" + images + " /* Images.xcassets */,")
line("\t\t\t\t" + grp_supporting + " /* Supporting Files */,")
line("\t\t\t);")
line("\t\t\tpath = IOS8Paper;")
line("\t\t\tsourceTree = \"<group>\";")
line("\t\t};")
line("\t\t" + grp_paper + " /* Paper */ = {")
line("\t\t\tisa = PBXGroup;")
line("\t\t\tchildren = (")
line("\t\t\t\t" + paper_vc + " /* PaperViewController.swift */,")
line("\t\t\t\t" + paper_theme + " /* PaperTheme.swift */,")
line("\t\t\t);")
line("\t\t\tpath = Paper;")
line("\t\t\tsourceTree = \"<group>\";")
line("\t\t};")
line("\t\t" + grp_supporting + " /* Supporting Files */ = {")
line("\t\t\tisa = PBXGroup;")
line("\t\t\tchildren = (")
line("\t\t\t\t" + infoplist + " /* Info.plist */,")
line("\t\t\t);")
line("\t\t\tname = \"Supporting Files\";")
line("\t\t\tsourceTree = \"<group>\";")
line("\t\t};")
line("\t\t" + grp_frameworks + " /* Frameworks */ = {")
line("\t\t\tisa = PBXGroup;")
line("\t\t\tchildren = (")
line("\t\t\t\t" + coregraphics + " /* CoreGraphics.framework */,")
line("\t\t\t\t" + foundation + " /* Foundation.framework */,")
line("\t\t\t\t" + uikit + " /* UIKit.framework */,")
line("\t\t\t);")
line("\t\t\tname = Frameworks;")
line("\t\t\tsourceTree = \"<group>\";")
line("\t\t};")
line("\t\t" + grp_products + " /* Products */ = {")
line("\t\t\tisa = PBXGroup;")
line("\t\t\tchildren = (")
line("\t\t\t\t" + app_product + " /* IOS8Paper.app */,")
line("\t\t\t);")
line("\t\t\tname = Products;")
line("\t\t\tsourceTree = \"<group>\";")
line("\t\t};")
line("/* End PBXGroup section */")
line("")
line("/* Begin PBXNativeTarget section */")
line("\t\t" + target + " /* IOS8Paper */ = {")
line("\t\t\tisa = PBXNativeTarget;")
line("\t\t\tbuildConfigurationList = " + cfglist_tgt + " /* Build configuration list for PBXNativeTarget \"IOS8Paper\" */;")
line("\t\t\tbuildPhases = (")
line("\t\t\t\t" + phase_sources + " /* Sources */,")
line("\t\t\t\t" + phase_frameworks + " /* Frameworks */,")
line("\t\t\t\t" + phase_resources + " /* Resources */,")
line("\t\t\t);")
line("\t\t\tbuildRules = (")
line("\t\t\t);")
line("\t\t\tdependencies = (")
line("\t\t\t);")
line("\t\t\tname = IOS8Paper;")
line("\t\t\tproductName = IOS8Paper;")
line("\t\t\tproductReference = " + app_product + " /* IOS8Paper.app */;")
line("\t\t\tproductType = \"com.apple.product-type.application\";")
line("\t\t};")
line("/* End PBXNativeTarget section */")
line("")
line("/* Begin PBXProject section */")
line("\t\t" + project + " /* Project object */ = {")
line("\t\t\tisa = PBXProject;")
line("\t\t\tattributes = {")
line("\t\t\t\tLastSwiftUpdateCheck = 1600;")
line("\t\t\t\tLastUpgradeCheck = 1600;")
line("\t\t\t\tORGANIZATIONNAME = Planta;")
line("\t\t\t\tTargetAttributes = {")
line("\t\t\t\t\t" + target + " = {")
line("\t\t\t\t\t\tCreatedOnToolsVersion = 16.4;")
line("\t\t\t\t\t\tLastSwiftMigration = 1600;")
line("\t\t\t\t\t};")
line("\t\t\t\t};")
line("\t\t\t};")
line("\t\t\tbuildConfigurationList = " + cfglist_proj + " /* Build configuration list for PBXProject \"IOS8Paper\" */;")
line("\t\t\tcompatibilityVersion = \"Xcode 3.2\";")
line("\t\t\tdevelopmentRegion = en;")
line("\t\t\thasScannedForEncodings = 0;")
line("\t\t\tknownRegions = (")
line("\t\t\t\ten,")
line("\t\t\t);")
line("\t\t\tmainGroup = " + grp_root + ";")
line("\t\t\tproductRefGroup = " + grp_products + " /* Products */;")
line("\t\t\tprojectDirPath = \"\";")
line("\t\t\tprojectRoot = \"\";")
line("\t\t\ttargets = (")
line("\t\t\t\t" + target + " /* IOS8Paper */,")
line("\t\t\t);")
line("\t\t};")
line("/* End PBXProject section */")
line("")
line("/* Begin PBXResourcesBuildPhase section */")
line("\t\t" + phase_resources + " /* Resources */ = {")
line("\t\t\tisa = PBXResourcesBuildPhase;")
line("\t\t\tbuildActionMask = 2147483647;")
line("\t\t\tfiles = (")
line("\t\t\t\t" + bf_images + " /* Images.xcassets in Resources */,")
line("\t\t\t);")
line("\t\t\trunOnlyForDeploymentPostprocessing = 0;")
line("\t\t};")
line("/* End PBXResourcesBuildPhase section */")
line("")
line("/* Begin PBXSourcesBuildPhase section */")
line("\t\t" + phase_sources + " /* Sources */ = {")
line("\t\t\tisa = PBXSourcesBuildPhase;")
line("\t\t\tbuildActionMask = 2147483647;")
line("\t\t\tfiles = (")
line("\t\t\t\t" + bf_appdelegate_m + " /* AppDelegate.m in Sources */,")
line("\t\t\t\t" + bf_paper_theme + " /* PaperTheme.swift in Sources */,")
line("\t\t\t\t" + bf_paper_vc + " /* PaperViewController.swift in Sources */,")
line("\t\t\t\t" + bf_viewcontroller_m + " /* ViewController.m in Sources */,")
line("\t\t\t);")
line("\t\t\trunOnlyForDeploymentPostprocessing = 0;")
line("\t\t};")
line("/* End PBXSourcesBuildPhase section */")
line("")


def settings_block(items):
    out = []
    out.append("\t\t\t\tbuildSettings = {")
    for it in items:
        out.append("\t\t\t\t\t" + it)
    out.append("\t\t\t\t};")
    return "\n".join(out)


proj_debug = [
    "ALWAYS_SEARCH_USER_PATHS = NO;",
    "CLANG_ANALYZER_NONNULL = YES;",
    "CLANG_CXX_LANGUAGE_STANDARD = \"gnu++0x\";",
    "CLANG_CXX_LIBRARY = \"libc++\";",
    "CLANG_ENABLE_MODULES = YES;",
    "CLANG_ENABLE_OBJC_ARC = YES;",
    "CLANG_ENABLE_OBJC_WEAK = YES;",
    "CLANG_WARN_BLOCK_CAPTURE_AUTORELEASING = YES;",
    "CLANG_WARN_BOOL_CONVERSION = YES;",
    "CLANG_WARN_COMMA = YES;",
    "CLANG_WARN_CONSTANT_CONVERSION = YES;",
    "CLANG_WARN_DEPRECATED_OBJC_IMPLEMENTATIONS = YES;",
    "CLANG_WARN_DIRECT_OBJC_ISA_USAGE = YES_ERROR;",
    "CLANG_WARN_EMPTY_BODY = YES;",
    "CLANG_WARN_ENUM_CONVERSION = YES;",
    "CLANG_WARN_INFINITE_RECURSION = YES;",
    "CLANG_WARN_INT_CONVERSION = YES;",
    "CLANG_WARN_NON_LITERAL_NULL_CONVERSION = YES;",
    "CLANG_WARN_OBJC_IMPLICIT_RETAIN_SELF = YES;",
    "CLANG_WARN_OBJC_LITERAL_CONVERSION = YES;",
    "CLANG_WARN_OBJC_ROOT_CLASS = YES_ERROR;",
    "CLANG_WARN_RANGE_LOOP_ANALYSIS = YES;",
    "CLANG_WARN_STRICT_PROTOTYPES = YES;",
    "CLANG_WARN_SUSPICIOUS_MOVE = YES;",
    "CLANG_WARN_UNREACHABLE_CODE = YES;",
    "CLANG_WARN__DUPLICATE_METHOD_MATCH = YES;",
    "COPY_PHASE_STRIP = NO;",
    "DEBUG_INFORMATION_FORMAT = dwarf;",
    "ENABLE_STRICT_OBJC_MSGSEND = YES;",
    "ENABLE_TESTABILITY = YES;",
    "GCC_C_LANGUAGE_STANDARD = gnu99;",
    "GCC_DYNAMIC_NO_PIC = NO;",
    "GCC_NO_COMMON_BLOCKS = YES;",
    "GCC_OPTIMIZATION_LEVEL = 0;",
    "GCC_PREPROCESSOR_DEFINITIONS = (",
    "\t\t\t\t\t\"DEBUG=1\",",
    "\t\t\t\t\t\"$(inherited)\",",
    "\t\t\t\t);",
    "GCC_WARN_64_TO_32_BIT_CONVERSION = YES;",
    "GCC_WARN_ABOUT_RETURN_TYPE = YES_ERROR;",
    "GCC_WARN_UNDECLARED_SELECTOR = YES;",
    "GCC_WARN_UNINITIALIZED_AUTOS = YES_AGGRESSIVE;",
    "GCC_WARN_UNUSED_FUNCTION = YES;",
    "GCC_WARN_UNUSED_VARIABLE = YES;",
    "IPHONEOS_DEPLOYMENT_TARGET = 8.0;",
    "MTL_ENABLE_DEBUG_INFO = YES;",
    "ONLY_ACTIVE_ARCH = YES;",
    "SDKROOT = iphoneos;",
    "TARGETED_DEVICE_FAMILY = \"1,2\";",
]

proj_release = [
    "ALWAYS_SEARCH_USER_PATHS = NO;",
    "CLANG_ANALYZER_NONNULL = YES;",
    "CLANG_CXX_LANGUAGE_STANDARD = \"gnu++0x\";",
    "CLANG_CXX_LIBRARY = \"libc++\";",
    "CLANG_ENABLE_MODULES = YES;",
    "CLANG_ENABLE_OBJC_ARC = YES;",
    "CLANG_ENABLE_OBJC_WEAK = YES;",
    "CLANG_WARN_BLOCK_CAPTURE_AUTORELEASING = YES;",
    "CLANG_WARN_BOOL_CONVERSION = YES;",
    "CLANG_WARN_COMMA = YES;",
    "CLANG_WARN_CONSTANT_CONVERSION = YES;",
    "CLANG_WARN_DEPRECATED_OBJC_IMPLEMENTATIONS = YES;",
    "CLANG_WARN_DIRECT_OBJC_ISA_USAGE = YES_ERROR;",
    "CLANG_WARN_EMPTY_BODY = YES;",
    "CLANG_WARN_ENUM_CONVERSION = YES;",
    "CLANG_WARN_INFINITE_RECURSION = YES;",
    "CLANG_WARN_INT_CONVERSION = YES;",
    "CLANG_WARN_NON_LITERAL_NULL_CONVERSION = YES;",
    "CLANG_WARN_OBJC_IMPLICIT_RETAIN_SELF = YES;",
    "CLANG_WARN_OBJC_LITERAL_CONVERSION = YES;",
    "CLANG_WARN_OBJC_ROOT_CLASS = YES_ERROR;",
    "CLANG_WARN_RANGE_LOOP_ANALYSIS = YES;",
    "CLANG_WARN_STRICT_PROTOTYPES = YES;",
    "CLANG_WARN_SUSPICIOUS_MOVE = YES;",
    "CLANG_WARN_UNREACHABLE_CODE = YES;",
    "CLANG_WARN__DUPLICATE_METHOD_MATCH = YES;",
    "COPY_PHASE_STRIP = YES;",
    "DEBUG_INFORMATION_FORMAT = \"dwarf-with-dsym\";",
    "ENABLE_NS_ASSERTIONS = NO;",
    "ENABLE_STRICT_OBJC_MSGSEND = YES;",
    "GCC_C_LANGUAGE_STANDARD = gnu99;",
    "GCC_NO_COMMON_BLOCKS = YES;",
    "GCC_OPTIMIZATION_LEVEL = s;",
    "GCC_WARN_64_TO_32_BIT_CONVERSION = YES;",
    "GCC_WARN_ABOUT_RETURN_TYPE = YES_ERROR;",
    "GCC_WARN_UNDECLARED_SELECTOR = YES;",
    "GCC_WARN_UNINITIALIZED_AUTOS = YES_AGGRESSIVE;",
    "GCC_WARN_UNUSED_FUNCTION = YES;",
    "GCC_WARN_UNUSED_VARIABLE = YES;",
    "IPHONEOS_DEPLOYMENT_TARGET = 8.0;",
    "MTL_ENABLE_DEBUG_INFO = NO;",
    "SDKROOT = iphoneos;",
    "TARGETED_DEVICE_FAMILY = \"1,2\";",
    "VALIDATE_PRODUCT = YES;",
]

tgt_debug = [
    "ALWAYS_EMBED_SWIFT_STANDARD_LIBRARIES = YES;",
    "ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;",
    "ASSETCATALOG_COMPILER_LAUNCHIMAGE_NAME = LaunchImage;",
    "CLANG_ENABLE_MODULES = YES;",
    "CODE_SIGN_IDENTITY = \"iPhone Developer\";",
    "\"CODE_SIGN_IDENTITY[sdk=iphoneos*]\" = \"iPhone Developer\";",
    "CURRENT_PROJECT_VERSION = 1;",
    "DEFINES_MODULE = YES;",
    "ENABLE_TESTABILITY = YES;",
    "GCC_PREPROCESSOR_DEFINITIONS = (",
    "\t\t\t\t\t\"DEBUG=1\",",
    "\t\t\t\t\t\"$(inherited)\",",
    "\t\t\t\t);",
    "INFOPLIST_FILE = IOS8Paper/Info.plist;",
    "IPHONEOS_DEPLOYMENT_TARGET = 8.0;",
    "LD_RUNPATH_SEARCH_PATHS = (",
    "\t\t\t\t\t\"$(inherited)\",",
    "\t\t\t\t\t\"@executable_path/Frameworks\",",
    "\t\t\t\t);",
    "MARKETING_VERSION = 1.0;",
    "PRODUCT_BUNDLE_IDENTIFIER = com.planta.ios8paper;",
    "PRODUCT_NAME = \"$(TARGET_NAME)\";",
    "SWIFT_EMIT_LOC_STRINGS = YES;",
    "SWIFT_OBJC_BRIDGING_HEADER = IOS8Paper/IOS8Paper-Bridging-Header.h;",
    "SWIFT_OPTIMIZATION_LEVEL = \"-Onone\";",
    "SWIFT_VERSION = 5.0;",
    "TARGETED_DEVICE_FAMILY = \"1,2\";",
]

tgt_release = [
    "ALWAYS_EMBED_SWIFT_STANDARD_LIBRARIES = YES;",
    "ASSETCATALOG_COMPILER_APPICON_NAME = AppIcon;",
    "ASSETCATALOG_COMPILER_LAUNCHIMAGE_NAME = LaunchImage;",
    "CLANG_ENABLE_MODULES = YES;",
    "CODE_SIGN_IDENTITY = \"iPhone Developer\";",
    "\"CODE_SIGN_IDENTITY[sdk=iphoneos*]\" = \"iPhone Developer\";",
    "CURRENT_PROJECT_VERSION = 1;",
    "DEFINES_MODULE = YES;",
    "INFOPLIST_FILE = IOS8Paper/Info.plist;",
    "IPHONEOS_DEPLOYMENT_TARGET = 8.0;",
    "LD_RUNPATH_SEARCH_PATHS = (",
    "\t\t\t\t\t\"$(inherited)\",",
    "\t\t\t\t\t\"@executable_path/Frameworks\",",
    "\t\t\t\t);",
    "MARKETING_VERSION = 1.0;",
    "PRODUCT_BUNDLE_IDENTIFIER = com.planta.ios8paper;",
    "PRODUCT_NAME = \"$(TARGET_NAME)\";",
    "SWIFT_EMIT_LOC_STRINGS = YES;",
    "SWIFT_OBJC_BRIDGING_HEADER = IOS8Paper/IOS8Paper-Bridging-Header.h;",
    "SWIFT_VERSION = 5.0;",
    "TARGETED_DEVICE_FAMILY = \"1,2\";",
]

line("/* Begin XCBuildConfiguration section */")
line("\t\t" + cfg_proj_debug + " /* Debug */ = {")
line("\t\t\tisa = XCBuildConfiguration;")
line(settings_block(proj_debug))
line("\t\t\tname = Debug;")
line("\t\t};")
line("\t\t" + cfg_proj_release + " /* Release */ = {")
line("\t\t\tisa = XCBuildConfiguration;")
line(settings_block(proj_release))
line("\t\t\tname = Release;")
line("\t\t};")
line("\t\t" + cfg_tgt_debug + " /* Debug */ = {")
line("\t\t\tisa = XCBuildConfiguration;")
line(settings_block(tgt_debug))
line("\t\t\tname = Debug;")
line("\t\t};")
line("\t\t" + cfg_tgt_release + " /* Release */ = {")
line("\t\t\tisa = XCBuildConfiguration;")
line(settings_block(tgt_release))
line("\t\t\tname = Release;")
line("\t\t};")
line("/* End XCBuildConfiguration section */")
line("")
line("/* Begin XCConfigurationList section */")
line("\t\t" + cfglist_proj + " /* Build configuration list for PBXProject \"IOS8Paper\" */ = {")
line("\t\t\tisa = XCConfigurationList;")
line("\t\t\tbuildConfigurations = (")
line("\t\t\t\t" + cfg_proj_debug + " /* Debug */,")
line("\t\t\t\t" + cfg_proj_release + " /* Release */,")
line("\t\t\t);")
line("\t\t\tdefaultConfigurationIsVisible = 0;")
line("\t\t\tdefaultConfigurationName = Release;")
line("\t\t};")
line("\t\t" + cfglist_tgt + " /* Build configuration list for PBXNativeTarget \"IOS8Paper\" */ = {")
line("\t\t\tisa = XCConfigurationList;")
line("\t\t\tbuildConfigurations = (")
line("\t\t\t\t" + cfg_tgt_debug + " /* Debug */,")
line("\t\t\t\t" + cfg_tgt_release + " /* Release */,")
line("\t\t\t);")
line("\t\t\tdefaultConfigurationIsVisible = 0;")
line("\t\t\tdefaultConfigurationName = Release;")
line("\t\t};")
line("/* End XCConfigurationList section */")
line("")
line("\t};")
line("\trootObject = " + project + " /* Project object */;")
line("}")

os.makedirs(PROJECT_DIR, exist_ok=True)
with open(PBX_PATH, "w") as f:
    f.write("\n".join(lines) + "\n")
print("Wrote", PBX_PATH)
