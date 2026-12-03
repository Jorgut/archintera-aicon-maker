# NITELAH icon size review

## Standalone renders

[24 and 48 px comparison](nitelah-size-review.png)

The sun and moon retain readable silhouettes at both sizes. At 24 px the sleep mask relies on its outer shape and nose notch. Its embossed eyes read more clearly at 48 px.

## SwiftUI context

[18, 24, and 48 px on NITELAH surface colors](nitelah-ui-colors.png)

NITELAH's [Bedtime Mode screen](https://github.com/Jorgut/nitelah/blob/f3770e5b8d35e4ce32c70bee831537cd08a87e98/ios/Nitelah/UI/NitelahBedtimeModeScreen.swift#L46) uses an 18 pt system moon symbol in its heading. The comparison uses NITELAH's [light and dark surface colors](https://github.com/Jorgut/nitelah/blob/f3770e5b8d35e4ce32c70bee831537cd08a87e98/ios/Nitelah/UI/NitelahTheme.swift), with the original transparent canvases resized directly. The 18 px row is a 1× design comparison. An 18 pt frame spans 54 physical pixels on a 3× iPhone.

The crescent remains identifiable on both surfaces at 18 px. The mask's eye marks are difficult to distinguish at that size. Use the crescent as the first candidate for a Bedtime Mode prototype and check its perceived size next to the current symbol. A 48 pt illustration provides more space for the mask's detail.

This review uses rendered PNGs and SwiftUI source. The three images have yet to be installed and checked in the running app.
