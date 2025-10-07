import numpy as np

def vector_interp(p1, p2, V1, V2, coord, dim):
    """
    Ypologizei tin timi V sto simeio coord pano sto efthigramo tmima p1 kai p2
    me grammiki parmboli sta V1 kai V2.

    Parametroi:
    
    p1, p2: dianismata 2 diastaseon
    V1, V2: dianismata timon gia paradeigma xroma RGB h UV syntetagmenes
    coord: i timi x kai ytoy shmeioy poy theoyme tin parembolh.
    dim:   1 gia xrisi x, 2 gia xrisi y

    Epistrefei:
    V: grammika parembalomeno dianisma (opws V1/V2)
    """
    # An ta p1 kai p2 exoun tin idia timi sthn diastasi dim, epistrefoume V1 
    if p1[dim - 1] == p2[dim - 1]:
        return V1

    # ypologismos sintelesti parembolis t
    t = (coord - p1[dim - 1]) / (p2[dim - 1] - p1[dim - 1])

    # paremboli metaksi V1 kai V2
    V = (1 - t) * V1 + t * V2
    return V
