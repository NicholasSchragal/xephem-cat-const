import re
import numpy as np
from pathlib import Path
import pandas as pd
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.simbad import Simbad

def simbadquery(name):

    # Convert any Messier objects to Messier ##, not just M###
    m = re.fullmatch(r"[Mm]\s*(\d{1,3})", name.strip())
    name = f"Messier {m.group(1)}" if m else name

    custom_simbad = Simbad()
    custom_simbad.add_votable_fields('ra(d)', 'dec(d)', 'flux(V)')

    result = custom_simbad.query_object(name)

    if result is None:
        raise ValueError(f"Object '{name}' not found in Simbad.")

    # Convert RA/Dec from degrees to sexagesimal strings
    ra_deg = result['RA_d'][0]      # decimal degrees
    dec_deg = result['DEC_d'][0]    # decimal degrees

    # Astroquery provides helper functions for formatting
    coord = SkyCoord(ra=ra_deg, dec=dec_deg, unit='deg')
    ra_str = coord.ra.to_string(unit='hour', sep=' ', precision=3)
    dec_str = coord.dec.to_string(unit='deg', sep=' ', precision=2, alwayssign=True)

    # V‑band magnitude may be missing (masked)
    vmag = result['FLUX_V'][0]
    if np.ma.is_masked(vmag):
        vmag = 4.0
    else:
        vmag = float(vmag)

    return {"ra": ra_str, "dec": dec_str, "vmag": vmag} 

def outputcat(
        cat_in,
        name_col = "name",
        query_col = None,
        ra_col = None,
        dec_col = None,
        vmag_col = None,
    ):

    if ra_col is None or dec_col is None:
        query_simbad = True

    df = pd.read_csv(cat_in)

    outname = Path(cat_in).stem + ".edb"

    cat_lines = []

    for i in range(len(df)):
        vmag = 4.0
        row = df.iloc[i]
        name = row[name_col]
        if query_simbad:
            if query_col is not None:
                query_id = row[query_col]
            else:
                query_id = name
            simbaddict = simbadquery(query_id)
            ra = simbaddict['ra']
            dec = simbaddict['dec']
            vmag = simbaddict['vmag']
        else:
            ra = row[ra_col]
            dec = row[dec_col]
        coords = SkyCoord(
            f"{ra} {dec}",
            unit = (u.hourangle, u.deg),
        )
    
        coord_str = coords.to_string(
            style = "hmsdms",
            sep = ":",
            precision = 2,
        )
        ra_str, dec_str = coord_str.split()
        
        cat_str = f"{name},f,{ra_str}|0.0,{dec_str}|0.0,{vmag:0.1f},2000,1\n"
        cat_lines.append(cat_str)
    
    with open(outname, 'w') as f:
        f.writelines(cat_lines)

if __name__ == "__main__":

    cat = "fall_targs.csv"

    outputcat(
        cat,
        name_col = "Catalog Name",
        query_col = "Target Identifier",
    )