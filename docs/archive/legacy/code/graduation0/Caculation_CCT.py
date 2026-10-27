# Method 1 -- Traditional Iteration
'''
1. Calculate the LMS (Long, Medium, Short, the eye reaction) values from the spectrum. (We use RGB values to represent the LMS values.)
2. Use the RGB values to caculate r, g, b values.
    r = R / (R + G + B)
    g = G / (R + G + B)
    b = B / (R + G + B)
3. Reduce the (r, g, b) values to (r & g) values, since r + g + b = 1.
   We can set b = 0 and renormalize r and g.
   r = r / (r + g)
   g = g / (r + g)
4. Transform the (r, g) values to (u, v)
    Function is unknown.
5. Iterate the minimum distance between the (u, v) values and the Planckian locus, until threshold is reached.
6. Return the temperature of the Color Temperature of that point on the Planckian locus.
'''

def Traditional_Iteration():
    # TODO: Implement the traditional iteration to calculate CCT.
    return -1

# Method 2 -- McCamy Approximation
"""
1. Get (r, g) as the way of traditional approach.
2. Caculate n by the formula: n = (r - 0.3320) / (g - 0.1858)
3. And the result can be calculated by the formula:
   CCT = 449 * n^3 + 3525 * n^2 + 6823.3 * n + 5520.33
"""
def McCamy_Approximation():
    # TODO: Implement the McCamy approximation to calculate CCT.
    return -1

# Method 3 -- Robertson Lookup Table
"""
1. Get (r, g) as the way of traditional approach.
2. Find the closest 2 pairs of (r, g) in the lookup table.
3. Caculate the distance between the (r, g) values and the pairs in the lookup table.
4. Use linear interpolation to find the CCT value.
"""
def Robertson_Lookup_Table():
    # TODO: Implement the Robertson lookup table to calculate CCT.
    return -1

# Method 4 -- Curve Fit
"""
1. Find some kind of statics to indicate the difference between the input spectrum and the Planckian locus.
2. Use curve fitting to find the best fit of the input spectrum to the specific Planckian locus.
3. Use the colour temperature of the specific Planckian locus as the output.
"""
def Curve_Fit():
    # TODO: Implement the curve fitting to calculate CCT.
    return -1