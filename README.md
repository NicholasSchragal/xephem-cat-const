# Xephem Catalog Constructor

This repository contains a very simple script that will convert a .csv file with a list of targets into catalogs compliant with the schema needed for input into Xephem.

# Installation

Just clone this repo and ensure you have the following dependencies installed in your desired python environment:

- Numpy
- Pandas
- Astropy
- Astroquery

# Use

Using this script requires modifying the `if __name__ == "__main__"` block at the bottom of the script with the path to the catalog in the variable "cat". Further, other arguments for the outputcal() fuction can be modified here. The script will output the Xephem catalog with the same name as the input .csv.

The output .edb file can then be moved to the control computer. Instructions for doing this can be found in the white 61" eyepiece observing binder.

The driver function of this script is the outputcal() function. Its arguments are as follows:
- cat_in: A string (or path-like object) that points to the .csv file you want to convert into an Xephem catalog
- name_col: The name of the column in the .csv file that contains the names of the objects that you want in the resulting catalog. Defaults to "name"
- query_col: (Optional) If you are not supplying RA & Dec for the objects, this is the name of the column that will be used in querying Simbad (so the names in this column should be resolvable). If this is not supplied, the name_col column name will be used.
- ra_col: (Optional) The name of the column in the .csv file that contains the Right Ascensions of the objects. If not supplied, Simbad will be queried
- dec_col: (Optional) The name of the column in the .csv file that contains the Declinations of the objects. If not supplied, Simbad will be queried
- vmag_col: (Optional) The name of the column in the .csv file that contains the V-band magnitudes of the objects. If not supplied, and RA & Dec are also not supplied, this will be retrieved from Simbad. If no V-band magnitude is available, it will be set to 4.0.