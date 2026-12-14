+++
title = "Grid Quality"

weight = 145
+++

## Overview ##

ResInsight provides some special grid quality results that can be calculated on demand to be visualized as cell result data or exported in a text file report. The results are calculated as static results, but given their own cell result type - "Quality Control". 

All angle results are given in degrees.

## Available results ##

When selecting a cell result to display, the following results are available for the "Quality Control" type:

#### COLLAPSED_FLAG ####

Set to 1 if the cell is collapsed vertically, meaning that any of the top face corners are very close to the corresponding bottom face
corners (distance less than 1e-5). This can indicate a degenerate cell shape. 

Set to 0 otherwise.

#### CONCAVE_PROJ_FLAG ####

Set to 1 if a cell is concave seen from above (XY plane). A cell is concave if one corner
is on or within the triangle formed by the other corners at top and/or base.

Set to 0 otherwise.

#### FAULTED_FLAG ####

For every corner point of the I+, I-, J+ and J- faces of the cell, checks the corresponding neighbour cell face corner points to see if the difference in the z
coordinate is non-zero (absolute value above 1e-5). If so, this cell corner is considered to be faulted. 

The result value is set to the number of faulted corners in the cell (maximum 24: 4 per face, 6 faces).

#### GAP_BELOW_FLAG ####

For every corner point of the bottom face of the cell, checks if the corresponding z value of the top face of the cell below is larger, meaning there is a gap between the cells. If so, the result value is set to 1.

Set to 0 otherwise.

#### ISOLATED_FLAG ####

For every face of an active cell, checks if the neighbour cell is active. If no active neighbour cells are found, the result value is set to 1.

Set to 0 otherwise.

#### NEGATIVE_THICKNESS_FLAG ####

Compares the corresponding top and bottom corners of the cell. If any bottom corner is above the top corner, the result value is set to 1.

Set to 0 otherwise.

#### MAXANGLE_SIDES ####

Calculates the angles of the four corners of all side faces (I+, I-, J+ and J-) and sets the result value to the largest angle found.

#### MAXANGLE_TOPBASE ####

Calculates the angles of the four corners of the top and bottom faces (K- and K+) and sets the result value to the largest angle found.

#### MAXANGLE_TOPBASE_PROJ ####

Calculates the angles of the four corners of the top and bottom faces (K- and K+), in the XY plane only, and sets the result value to the largest angle found.

#### MAX_PILLAR_DEVIATION ####

Calculates the angles between all four pillars in a cell and the Z axis and sets the result value to the largest angle found.

#### MINANGLE_SIDES ####

Calculates the angles of the four corners of all side faces (I+, I-, J+ and J-) and sets the result value to the smallest angle found.

#### MINANGLE_TOPBASE ####

Calculates the angles of the four corners of the top and bottom faces (K- and K+) and sets the result value to the smallest angle found.

#### MAXANGLE_TOPBASE_PROJ ####

Calculates the angles of the four corners of the top and bottom faces (K- and K+), in the XY plane only, and sets the result value to the smallest angle found.

### Export Grid Quality Report ###

By right-clicking on the Cell Result entry of a 3D view in the Project Tree, **Export Grid Quality Report** can be selected. A window similiar to this will show up:

![](/images/calculated-data/gridqualityexport.png)

Here you can select the output file to use as well as how much details to include in the report. 

The report will contain two sections, first a general summary of the grid quality results. Then a *Details* section that you can configure by turning on or off options in the export window, as well as define limits for when to include a cell in the report.