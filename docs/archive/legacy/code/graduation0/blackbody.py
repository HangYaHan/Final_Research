import numpy as np
import colour

def generate_cct_compatible_blackbody(temperature, wavelength_range=(380, 780), step=5):
    """
    生成与colour库兼容的黑体光谱 (W/(m²·nm·sr))
    
    Parameters:
    temperature (float): 开尔文温度
    wavelength_range (tuple): 波长范围(nm)
    step (int): 波长步长(nm)

    Returns:
    list: (波长, 强度) 元组列表
    """
    # 使用CODATA 2018精确常数
    h = 6.62607015e-34    # 普朗克常数 (J·s)
    c = 299792458         # 光速 (m/s)
    k = 1.380649e-23      # 玻尔兹曼常数 (J/K)
    
    start_wl, end_wl = wavelength_range
    wavelengths_nm = np.arange(start_wl, end_wl + step, step)
    wavelengths_m = wavelengths_nm * 1e-9  # nm -> m
    
    # 预计算常数
    c1 = 2 * h * c**2     # 第一辐射常数
    c2 = h * c / k        # 第二辐射常数
    
    # 普朗克公式 + 单位转换
    intensities = (c1 / (wavelengths_m**5)) / (np.exp(c2 / (wavelengths_m * temperature)) - 1)
    intensities *= 1e9    # W/(m³·sr) -> W/(m²·nm·sr)
    
    return list(zip(wavelengths_nm, intensities))

def calculate_CCT(spectrum):
    """
    计算CCT (Correlated Color Temperature) 的函数
    
    Parameters:
    spectrum (list): 黑体光谱列表 [(波长, 强度), ...]

    Returns:
    float: 计算得到的CCT值
    """
    try:
        # 创建SpectralDistribution
        spectrum_dict = {int(round(wl)): intensity for wl, intensity in spectrum}
        spd = colour.SpectralDistribution(spectrum_dict)
        
        # 计算XYZ
        XYZ = colour.sd_to_XYZ(spd)
        
        # 转换为xy色度坐标
        xy = colour.XYZ_to_xy(XYZ)
        
        # 计算CCT
        CCT = colour.xy_to_CCT(xy, method='McCamy 1992')
        
        return CCT
    except Exception as e:
        print(f"CCT计算错误: {e}")
        return None