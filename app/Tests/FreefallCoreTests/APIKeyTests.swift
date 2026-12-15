import Testing
@testable import FreefallCore

@Suite struct APIKeyTests {
    @Test func pasteKeepsTheKeyAndDropsSurroundingWhitespace() {
        #expect(APIKey.clean("  sk-or-v1-abc123\n") == "sk-or-v1-abc123")
        #expect(APIKey.clean("\n\tsk-ant-42 \t") == "sk-ant-42")
        #expect(APIKey.clean("sk-123") == "sk-123")
    }

    @Test func emptyOrWhitespaceOnlyPasteIsIgnored() {
        #expect(APIKey.clean("   \n\t ") == "")
        #expect(APIKey.clean("") == "")
    }
}
