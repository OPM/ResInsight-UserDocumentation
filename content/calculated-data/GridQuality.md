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

#### INACTIVE_NNC_FLAG ####

If an NNC from any face of the cell goes to an inactive cell, this result value is set to 1.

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

### Additional NNC checks ###

The following checks are done for NNC connections and their results are added to the text report:

#### Has NNC ####

Set to 1 if the cell has at least one NNC defined. Set to 0 otherwise. (Uses the static *riNncCells* result for this information.)

#### Connection between inactive cells ####

An NNC is defined between two inactive cells.

#### Connection between non-overlapping cells ####

An NNC is defined between cells that share no common face area.

### Export Grid Quality Report ###

To create a grid quality report, right-click on a Grid in the 3d View Project Tree, and choose **Grid Quality Report**. A window similar to this will show up:

![](/images/calculated-data/gridqualityexport.png)

Here you can select what to include in the report as well as the limits used for some of the results. 

The report will contain two sections:
 - A summary of the grid quality results. 
 - A details section that you can configure by turning on or off options in the export window.

 Click OK to generate the report. A dockable **Report** window will open with three tabs:
 - *Summary* - a report summary showing the number of cells found for each criteria.
 - *Details* - detailed listing of cell indexes, pillar columns and NNCs found for each criteria.
 - *Export* - export the report to a file, optionally including the details.

In the Summary and Details tabs, you can use the right-click menu to copy text and search for a specific text.

A list of I J K cell indexes from the details tab can be used in a User Defined IJK cell filter by copying the range of cells from the details report and right-clicking the Cells property edit in the cell filter property editor and selecting *Paste*.

