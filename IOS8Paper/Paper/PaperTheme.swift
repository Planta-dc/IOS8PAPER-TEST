import UIKit

/// Paper-inspired color palette.
///
/// Exposed to Objective-C with `@objc` so the legacy Objective-C view
/// controllers can consume the same palette the Swift code uses.
@objc public class PaperTheme: NSObject {

    @objc public static func paperBackgroundColor() -> UIColor {
        return UIColor(white: 0.98, alpha: 1.0)
    }

    @objc public static func inkColor() -> UIColor {
        return UIColor(white: 0.15, alpha: 1.0)
    }

    @objc public static func accentColor() -> UIColor {
        return UIColor(red: 0.20, green: 0.55, blue: 0.80, alpha: 1.0)
    }
}
