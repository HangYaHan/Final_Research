import numpy as np
import colour
import matplotlib.pyplot as plt
from blackbody import generate_cct_compatible_blackbody, calculate_CCT

def test_cct_accuracy():
    """Test the accuracy of CCT calculation"""
    print("=== CCT Accuracy Test ===")
    print("Input Temp (K)  ->  Calculated CCT (K)  ->  Error (K)  ->  Relative Error (%)")
    print("-" * 65)
    
    test_temperatures = [2000, 2700, 3000, 4000, 5000, 5778, 6500, 8000, 10000]
    
    for temp in test_temperatures:
        # Generate blackbody spectrum using your function
        spectrum = generate_cct_compatible_blackbody(temp, (380, 780), 5)
        
        # Calculate CCT
        calculated_cct = calculate_CCT(spectrum)
        
        if calculated_cct is not None:
            error = abs(temp - calculated_cct)
            relative_error = (error / temp) * 100
            print(f"{temp:8.0f}      ->  {calculated_cct:8.1f}     ->  {error:6.1f}  ->  {relative_error:8.2f}")
        else:
            print(f"{temp:8.0f}      ->     Calculation Failed")

def compare_with_colour_library():
    """Compare with colour library's standard implementation"""
    print("\n=== Comparison with colour Library Blackbody Spectrum ===")
    
    test_temperatures = [3000, 5778, 6500]
    
    for temp in test_temperatures:
        print(f"\nTemperature: {temp} K")
        print("Wavelength(nm)  Your Implementation     colour Library     Ratio        Difference (%)")
        print("-" * 55)
        
        # Your implementation
        your_spectrum = generate_cct_compatible_blackbody(temp, (380, 780), 20)  # Use 20nm step to reduce output
        
        # colour library standard implementation
        shape = colour.SpectralShape(380, 780, 20)
        colour_spectrum = colour.sd_blackbody(temp, shape)
        
        # Compare first 10 data points
        for i in range(min(10, len(your_spectrum))):
            wl, your_intensity = your_spectrum[i]
            colour_intensity = colour_spectrum[wl]
            
            ratio = your_intensity / colour_intensity if colour_intensity != 0 else 0
            diff_percent = abs(your_intensity - colour_intensity) / colour_intensity * 100 if colour_intensity != 0 else 0
            
            print(f"{wl:6.0f}    {your_intensity:.3e}  {colour_intensity:.3e}  {ratio:.6f}  {diff_percent:8.2f}")

def test_spectrum_shape():
    """Test spectrum shape consistency"""
    print("\n=== Spectrum Shape Consistency Test ===")
    
    temp = 5778  # Solar temperature
    
    # Generate two spectra
    your_spectrum = generate_cct_compatible_blackbody(temp, (380, 780), 5)
    
    shape = colour.SpectralShape(380, 780, 5)
    colour_spectrum = colour.sd_blackbody(temp, shape)
    
    # Extract data
    your_wavelengths, your_intensities = zip(*your_spectrum)
    colour_wavelengths = list(colour_spectrum.wavelengths)
    colour_intensities = [colour_spectrum[wl] for wl in colour_wavelengths]
    
    # Normalize to compare shapes
    your_intensities_norm = np.array(your_intensities) / np.max(your_intensities)
    colour_intensities_norm = np.array(colour_intensities) / np.max(colour_intensities)
    
    # Calculate correlation coefficient
    correlation = np.corrcoef(your_intensities_norm, colour_intensities_norm)[0, 1]
    
    # Calculate RMSE
    rmse = np.sqrt(np.mean((your_intensities_norm - colour_intensities_norm)**2))
    
    print(f"Temperature: {temp} K")
    print(f"Spectrum Shape Correlation: {correlation:.6f}")
    print(f"Normalized RMSE: {rmse:.6f}")
    print(f"Shape Consistency: {'Excellent' if correlation > 0.999 else 'Good' if correlation > 0.99 else 'Needs Improvement'}")

def plot_spectrum_comparison():
    """Plot spectrum comparison"""
    print("\n=== Generating Spectrum Comparison Plot ===")
    
    temperatures = [3000, 5778, 6500]
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    for i, temp in enumerate(temperatures):
        ax = axes[i]
        
        # Your implementation
        your_spectrum = generate_cct_compatible_blackbody(temp, (380, 780), 5)
        your_wavelengths, your_intensities = zip(*your_spectrum)
        
        # colour library implementation
        shape = colour.SpectralShape(380, 780, 5)
        colour_spectrum = colour.sd_blackbody(temp, shape)
        colour_wavelengths = list(colour_spectrum.wavelengths)
        colour_intensities = [colour_spectrum[wl] for wl in colour_wavelengths]
        
        # Normalize
        your_intensities_norm = np.array(your_intensities) / np.max(your_intensities)
        colour_intensities_norm = np.array(colour_intensities) / np.max(colour_intensities)
        
        # Plot
        ax.plot(your_wavelengths, your_intensities_norm, 'b-', label='Your Implementation', linewidth=2)
        ax.plot(colour_wavelengths, colour_intensities_norm, 'r--', label='colour Library', linewidth=2, alpha=0.7)
        
        ax.set_xlabel('Wavelength (nm)')
        ax.set_ylabel('Normalized Intensity')
        ax.set_title(f'Blackbody Spectrum {temp} K')
        ax.grid(True, alpha=0.3)
        ax.legend()
    
    plt.tight_layout()
    plt.savefig('spectrum_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("Spectrum comparison plot saved as 'spectrum_comparison.png'")

def comprehensive_cct_test():
    """Comprehensive CCT test"""
    print("\n=== Comprehensive CCT Test ===")
    print("Compare your implementation and colour library in CCT calculation")
    print()
    print("Temp(K)   Your CCT(K)   colour CCT(K)   Diff(K)   Your Error(K)   colour Error(K)")
    print("-" * 80)
    
    test_temperatures = [2000, 3000, 4000, 5000, 5778, 6500, 8000, 10000]
    
    for temp in test_temperatures:
        # Your implementation
        your_spectrum = generate_cct_compatible_blackbody(temp, (380, 780), 5)
        your_cct = calculate_CCT(your_spectrum)
        
        # colour library implementation
        shape = colour.SpectralShape(380, 780, 5)
        colour_spectrum = colour.sd_blackbody(temp, shape)
        XYZ_colour = colour.sd_to_XYZ(colour_spectrum)
        xy_colour = colour.XYZ_to_xy(XYZ_colour)
        colour_cct = colour.xy_to_CCT(xy_colour, method='McCamy 1992')
        
        if your_cct is not None:
            cct_diff = abs(your_cct - colour_cct)
            your_error = abs(temp - your_cct)
            colour_error = abs(temp - colour_cct)
            
            print(f"{temp:6.0f}    {your_cct:8.1f}     {colour_cct:8.1f}       {cct_diff:6.1f}    {your_error:8.1f}      {colour_error:8.1f}")
        else:
            print(f"{temp:6.0f}       Calculation Failed")

def analyze_errors():
    """Analyze error sources"""
    print("\n=== Error Analysis ===")
    
    temp = 5778
    
    # Test effect of different wavelength ranges
    ranges = [(380, 780), (400, 700), (450, 650)]
    print("Effect of wavelength range on CCT calculation:")
    for wl_range in ranges:
        spectrum = generate_cct_compatible_blackbody(temp, wl_range, 5)
        cct = calculate_CCT(spectrum)
        if cct:
            error = abs(temp - cct)
            print(f"  {wl_range[0]}-{wl_range[1]}nm: CCT = {cct:.1f} K,  Error = {error:.1f} K")
    
    # Test effect of different steps
    steps = [1, 5, 10, 20]
    print(f"\nEffect of step size on CCT calculation:")
    for step in steps:
        try:
            spectrum = generate_cct_compatible_blackbody(temp, (380, 780), step)
            cct = calculate_CCT(spectrum)
            if cct:
                error = abs(temp - cct)
                print(f"  {step}nm step: CCT = {cct:.1f} K,  Error = {error:.1f} K")
        except Exception as e:
            print(f"  {step}nm step: Calculation Failed - {e}")

if __name__ == "__main__":
    # Run all tests
    test_cct_accuracy()
    compare_with_colour_library()
    test_spectrum_shape()
    comprehensive_cct_test()
    analyze_errors()
    
    # Generate comparison plot
    try:
        plot_spectrum_comparison()
    except Exception as e:
        print(f"Plotting failed: {e}")
    
    print("\n=== Summary ===")
    print("1. CCT accuracy test completed")
    print("2. Spectrum comparison with colour library completed")
    print("3. Error analysis completed")
    print("4. If all tests pass, your implementation is correct")
