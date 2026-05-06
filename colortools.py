import numpy as np

# Returns the desired color in an RGB hex format (ex. Red -> #FF0000)
def wavelength_to_rgb(Wavelength: int) -> str:
    factor: float
    Red: float; Green: float; Blue: float
    Gamma: float = 0.8
    IntensityMax: int = 255

    if (Wavelength >= 380) and (Wavelength < 440):
        Red = -(Wavelength - 440) / (440 - 380)
        Green = 0.0
        Blue = 1.0
    elif((Wavelength >= 440) and (Wavelength < 490)):
        Red = 0.0
        Green = (Wavelength - 440) / (490 - 440)
        Blue = 1.0
    elif((Wavelength >= 490) and (Wavelength < 510)):
        Red = 0.0
        Green = 1.0
        Blue = -(Wavelength - 510) / (510 - 490)
    elif((Wavelength >= 510) and (Wavelength < 580)):
        Red = (Wavelength - 510) / (580 - 510)
        Green = 1.0
        Blue = 0.0
    elif((Wavelength >= 580) and (Wavelength < 645)):
        Red = 1.0
        Green = -(Wavelength - 645) / (645 - 580)
        Blue = 0.0
    elif((Wavelength >= 645) and (Wavelength < 781)):
        Red = 1.0
        Green = 0.0
        Blue = 0.0
    else:
        Red = 0.0
        Green = 0.0
        Blue = 0.0
    
    # Let the intensity fall off near the vision limits
    if((Wavelength >= 380) and (Wavelength < 420)):
        factor = 0.3 + 0.7 * (Wavelength - 380) / (420 - 380)
    elif((Wavelength >= 420) and (Wavelength < 701)):
        factor = 1.0
    elif((Wavelength >= 701) and (Wavelength < 781)):
        factor = 0.3 + 0.7 * (780 - Wavelength) / (780 - 700)
    else:
        factor = 0.0
    
    rgb = [0,0,0]

    # Don't want 0^x = 1 for x <> 0
    rgb[0] = hex(0 if Red == 0.0 else int(np.round(IntensityMax * np.pow(Red * factor, Gamma))))
    rgb[1] = hex(0 if Green == 0.0 else int(np.round(IntensityMax * np.pow(Green * factor, Gamma))))
    rgb[2] = hex(0 if Blue == 0.0 else int(np.round(IntensityMax * np.pow(Blue * factor, Gamma))))

    if len(rgb[0]) == 3: rgb[0] += '0'
    if len(rgb[1]) == 3: rgb[1] += '0'
    if len(rgb[2]) == 3: rgb[2] += '0'

    return f"#{rgb[0][2]}{rgb[0][3]}{rgb[1][2]}{rgb[1][3]}{rgb[2][2]}{rgb[2][3]}".upper()
