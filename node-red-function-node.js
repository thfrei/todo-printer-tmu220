
/**
 * A mapping of common Unicode characters to their CP437 byte codes.
 * You can extend this map with any other characters you need.
 * A full map can be found online by searching "Unicode to CP437 mapping".
 */
const UNICODE_TO_CP437_MAP = {
    '€': 128, 'ü': 129, 'é': 130, 'â': 131, 'ä': 132, 'à': 133, 'å': 134, 'ç': 135,
    'ê': 136, 'ë': 137, 'è': 138, 'ï': 139, 'î': 140, 'ì': 141, 'Ä': 142, 'Å': 143,
    'É': 144, 'æ': 145, 'Æ': 146, 'ô': 147, 'ö': 148, 'ò': 149, 'û': 150, 'ù': 151,
    'ÿ': 152, 'Ö': 153, 'Ü': 154, 'ø': 155, '£': 156, 'Ø': 157, '×': 158, 'ƒ': 159,
    'á': 160, 'í': 161, 'ó': 162, 'ú': 163, 'ñ': 164, 'Ñ': 165, 'ª': 166, 'º': 167,
    '¿': 168, '®': 169, '¬': 170, '½': 171, '¼': 172, '¡': 173, '«': 174, '»': 175,
    '░': 176, '▒': 177, '▓': 178, '│': 179, '┤': 180, 'Á': 181, 'Â': 182, 'À': 183,
    '©': 184, '╣': 185, '║': 186, '╗': 187, '╝': 188, '¢': 189, '¥': 190, '┐': 191,
    '└': 192, '┴': 193, '┬': 194, '├': 195, '─': 196, '┼': 197, 'ã': 198, 'Ã': 199,
    '╚': 200, '╔': 201, '╩': 202, '╦': 203, '╠': 204, '═': 205, '╬': 206, '¤': 207,
    'ð': 208, 'Ð': 209, 'Ê': 210, 'Ë': 211, 'È': 212, 'ı': 213, 'Í': 214, 'Î': 215,
    'Ï': 216, '┘': 217, '┌': 218, '█': 219, '▄': 220, '¦': 221, 'Ì': 222, '▀': 223,
    'Ó': 224, 'ß': 225, 'Ô': 226, 'Ò': 227, 'õ': 228, 'Õ': 229, 'µ': 230, 'þ': 231,
    'Þ': 232, 'Ú': 233, 'Û': 234, 'Ù': 235, 'ý': 236, 'Ý': 237, '¯': 238, '´': 239,
    '­': 240, '±': 241, '‗': 242, '¾': 243, '¶': 244, '§': 245, '÷': 246, '¸': 247,
    '°': 248, '¨': 249, '·': 250, '¹': 251, '³': 252, '²': 253, '■': 254, ' ': 255
};

/**
 * Encodes a JavaScript string (UTF-16) into a CP437 Buffer without external libraries.
 * @param {string} text The string to encode.
 * @returns {Buffer}
 */
function encodeCp437(text) {
    const bytes = [];
    for (let i = 0; i < text.length; i++) {
        const char = text[i];
        const charCode = char.charCodeAt(0);

        if (charCode < 128) {
            // It's a standard ASCII character, the code is the same.
            bytes.push(charCode);
        } else {
            // It's a special character, look it up in our map.
            const cp437Code = UNICODE_TO_CP437_MAP[char];
            if (cp437Code === undefined) {
                // If character is not in the map, replace with '?'
                bytes.push(63); // 63 is the ASCII code for '?'
            } else {
                bytes.push(cp437Code);
            }
        }
    }
    return Buffer.from(bytes);
}
/**
 * Generates the command to set the text size (width and height).
 * @param {number} width - The width multiplier (1-8).
 * @param {number} height - The height multiplier (1-8).
 * @returns {Buffer}
 */
function setTextSize(width, height) {
    // Ensure width and height are within the valid range (1-8)
    const clampedWidth = Math.max(1, Math.min(width, 8));
    const clampedHeight = Math.max(1, Math.min(height, 8));

    const n = (clampedWidth - 1) * 16 + (clampedHeight - 1);

    // The command is GS ! n
    return Buffer.from([0x1d, 0x21, n]);
}

function getFormattedDateTime() {
    const now = new Date();

    const day = now.getDate();
    const month = now.getMonth() + 1; // JavaScript months are 0-indexed, so we add 1
    const year = now.getFullYear();

    const hours = String(now.getHours()).padStart(2, '0');
    const minutes = String(now.getMinutes()).padStart(2, '0');

    // Construct the final string with two trailing spaces as in your example
    const formattedString = `${day}.${month}.${year} - ${hours}:${minutes} `;

    return formattedString;
}

/**
 * Splits a string message into an array of substrings using a functional approach.
 * The split occurs every 36 characters, or on every newline character ('\n').
 *
Output:
[
  "This is a long line that should be s",
  "plit based on length.",
  "And this is a new line.",
  "This line is exactly 36 characters!"
]
 *
 * @param {string} message The input string to split.
 * @returns {string[]} An array of substrings.
 */
function splitMessageFunctional(message) {
  return message.split('\n').flatMap(line => {
    if (line.length === 0) return [line]; // Preserve empty lines from original message
    
    const chunks = [];
    for (let i = 0; i < line.length; i += 36) {
      chunks.push(line.substring(i, i + 36));
    }
    return chunks;
  });
}

let payload;
const setCp437Command = Buffer.from([0x1b, 0x74, 0x00]);
const setDoubleStrike = Buffer.from([0x1b, 0x47, 0x01]);
const setSingleStrike = Buffer.from([0x1b, 0x47, 0]);
const setBlackColor = Buffer.from([0x1b, 0x72, 0x00]);
const setRedColor = Buffer.from([0x1b, 0x72, 0x01]);
const cut = Buffer.from([0x1D, 0x56, 0x42, 0x00]);
const setAlignLeft = Buffer.from([0x1b, 0x61, 0]);
const setAlignCenter = Buffer.from([0x1b, 0x61, 1]);
const setAlignRight = Buffer.from([0x1b, 0x61, 2]);
const setLineHeightSingle = Buffer.from([0x1b, 0x33, 0x13])
const setLineHeightNormal = Buffer.from([0x1b, 0x32])
const setNormalSize = Buffer.from([0x1b, 0x33, 32])
const setDoubleWidth = Buffer.from([0x1b, 0x33, 0x10])
// const setDoubleWidthHeight = Buffer.from([0x1b, 0x33, 0x01])
const setBold = Buffer.from([0x1b, 0x45, 1]);
const setBoldOff = Buffer.from([0x1b, 0x45, 0]);



function todo(message) {

    const messageArray = splitMessageFunctional(message);

    let lines;
    for (message of messageArray) {
        lines = [...lines,
        encodeCp437("│                                      │\r"),
        setDoubleStrike,
        encodeCp437(message + "\r"),
        encodeCp437(message + "\r"),
        setSingleStrike,
        encodeCp437("\n"),]
    }

    return Buffer.concat([
        setCp437Command,
        setBlackColor,
        setAlignCenter,
        setLineHeightSingle,
        setSingleStrike,
        encodeCp437("┌──────────────────────────────────────┐\n"),
        encodeCp437("│                                      │\n"),
        encodeCp437("│                                      │\n"),
        ...lines,
        encodeCp437("│                                      │\n"),
        encodeCp437("│                                      │\n"),
        encodeCp437("└──────────────────────────────────────┘\n"),
        setAlignRight,
        encodeCp437(getFormattedDateTime()),
        encodeCp437("\n\n\n\n"),
        cut
    ]);
}

const message = msg.payload
payload = todo(message)

msg.payload = payload;
msg.type = "buffer"
return msg;