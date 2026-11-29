import Foundation

enum AOCError: Error {
    case invalidUTF8(path: String)
}

func inputPath(day: Int) -> String {
    "inputs/Day_\(day).txt"
}

func readLines(day: Int) throws -> [String] {
    let path = inputPath(day: day)
    guard let contents = String(data: try Data(contentsOf: URL(fileURLWithPath: path)),
                                encoding: .utf8) else {
        throw AOCError.invalidUTF8(path: path)
    }

    return contents.split(whereSeparator: \.isNewline).map(String.init)
}
