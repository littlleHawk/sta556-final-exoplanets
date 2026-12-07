# Exoplanets

Sakina Lord | STA556 Fall 2026

An exploration or reporducible workflows and analysis of exoplanets discovered using the Transit and Radial Velocity method. This analysis uses data from the [NASA Exoplanet archive](https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=PSCompPars) [1] Planetary Systems Composite Data (`pscomppars`) data set.

This dataset contains information about known exoplanets and is derived from the Planetary Systems (`ps`) dataset in the same Exoplanet Archive using the `default_flg` value. How this is done precisely can be found in the data set [documentation](https://exoplanetarchive.ipac.caltech.edu/docs/pscp_about.html) [2].

Supporting functions are found in `src`, figures are saved to `figures`, and data is saved to `data`. Refreshing the data creates a new `provenance.txt` file with the source URL, query run through the Exoplanet Archive's TAP service, date and time of data pull, and the length of the retrieved dataset.

## How to generate the report

## As-is

To create the report using the data original to it, run from repository root using:

```{bash}
source final_proj/bin/activate
quarto render reports/final_report.qmd
```

## With newest data

New exoplanets are always being discovered! To refresh the data to the most recent update in [1], open `reports/final_report.qmd` and set `REFRESH = True`. Then, run from root using:

```{bash}
source final_proj/bin/activate
quarto render reports/final_report.qmd
```

Note the prose in the report may change in the light of new data.

## Sources

- [1] <https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls&config=PSCompPars>
- [2] <https://exoplanetarchive.ipac.caltech.edu/docs/pscp_about.html>
- [3] <https://www.markdownlang.com/extended/tables.html>
- [4] <https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html>
- [5] <https://www.exoplanetatlas.com/guides/discovery-methods>
- [6] <https://exoplanetarchive.ipac.caltech.edu/docs/pscp_calc.html>
- [7] <https://benjaminmlucas.github.io/STA556/>
