import Foundation

/// Text handling for the API-key fields in onboarding and Settings. Password
/// managers usually copy a trailing newline with the key, and a paste of only
/// whitespace is no key at all: both are cleaned here before they are saved.
public enum APIKey {
    /// The key without surrounding whitespace or newlines.
    public static func clean(_ text: String) -> String {
        text.trimmingCharacters(in: .whitespacesAndNewlines)
    }
}
