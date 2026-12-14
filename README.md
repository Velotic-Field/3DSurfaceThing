# 3DSurfaceThing

This ThingWorx example displays a topographic 3D surface in a mashup. The release bundle includes the `plotlyTest` mashup, a Data Shape and Data Table, sample elevation data, and two prebuilt Plotly extensions from James McCuen's ThingWorx Labs projects.

[Download the v0.1.0 demo bundle](https://github.com/Velotic-Field/3DSurfaceThing/releases/tag/v0.1.0).

## Run the demo

1. Unpack `3DSurfaceThing-v0.1.0.zip`. In ThingWorx Composer, import `PlotlyChartLibrary-dev-1.0.192.zip` as an extension, then import `PlotlyPlots.zip` as an extension.
2. Import `DataShapes_plotly3Datashape.xml` and then `Things_plotly3Datatable.xml` as entities. This creates the Data Shape and the `plotly3Datatable` Data Table.
3. Import `plotly3Datatable-Data.zip` as **Data** to load the sample rows.
4. Import `Mashups_plotlyTest.xml` as an entity, then open `plotlyTest` and select **View Mashup**.

## Use your own data

The example Data Shape has numeric `xdata`, `ydata`, and `zdata` fields for a regular grid and its elevations. The Surface Plot widget groups rows by the configured X axis field and reads the configured Z field in row order within each group. When supplying your own data, return rows in consistent Y order within each X group. [Plotly surface plot examples](https://plotly.com/javascript/3d-surface-plots/)

## Compatibility

The example entities were exported from ThingWorx 8.5.3. The extension packages retain their original builds. The charting extension references `https://cdn.plot.ly/plotly-latest.min.js` in its metadata. Compatibility with later ThingWorx versions and live rendering have not been verified for this release.

## Build the extensions from source

The `extensions/PlotlyChartingKit` and `extensions/PlotlyPlots` folders contain the package metadata and JavaScript and CSS widget files. To rebuild both ThingWorx extension ZIPs, run `python tools/package_extensions.py` from the repository root with Python 3. The ZIPs are written to `dist/`. Download the release bundle for the sample mashup and data.

## Source and credits

The original extension source is available in [ThingworxPlotlyChartingSDK](https://github.com/jmccuen/ThingworxPlotlyChartingSDK) and [ThingworxPlotlyExamplePlots](https://github.com/jmccuen/ThingworxPlotlyExamplePlots). The example uses the **Surface Plot** widget. The PlotlyPlots package also includes time series, label, and pie widgets.

<!-- VELOTIC-LEGAL-START (INTERIM) -->
### Disclaimer
This sample code is not a Velotic product, is not supported by Velotic, and has not been reviewed for security. Velotic will not accept support cases for it and has no obligation to maintain, update or fix it. It was written for specific product versions at a specific point in time and may not work with other versions. You assume all risk of using it, including security risk.

### License
MIT License

Copyright (c) 2026 InnovatePro Management USA LLC d/b/a Velotic

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
<!-- VELOTIC-LEGAL-END -->

The bundled Plotly components retain their upstream licenses. See [Third-party notices](THIRD_PARTY_NOTICES.md).
