import marimo

__generated_with = "0.19.2"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(r"""
    # Open Channel Discharge Calculator

    Calculate volumetric discharge rate using the formula:
    **Q = (w × d × l × a) / t × c**

    Where:
    - Q: Discharge rate (m³/s)
    - w: Average width (m)
    - d: Average depth (m)
    - l: Length (m)
    - a: Roughness coefficient (0.8 for rough [boulders], 0.9 for smooth [mud, sand])
    - t: Average time (s)
    - c: Correction factor
    """)
    return


@app.cell
def _(mo):
    # Inputs
    length = mo.ui.text(
        value="", label="Length (m)"
    )
    widths = mo.ui.array(
        [mo.ui.text(value="", label=f"Width {i+1} (m)") for i in range(3)],
        label="Widths (m) - Enter up to 3 measurements"
    )
    depths = mo.ui.array(
        [mo.ui.text(value="", label=f"Depth {i+1} (m)") for i in range(3)],
        label="Depths (m) - Enter up to 3 measurements"
    )
    times = mo.ui.array(
        [mo.ui.text(value="", label=f"Time {i+1} (s)") for i in range(3)],
        label="Times (s) - Enter up to 3 measurements"
    )
    roughness = mo.ui.slider(
        start=0.7, stop=1.0, step=0.01, value=0.85, label="Roughness Coefficient"
    )
    correction = mo.ui.number(
        start=0.8, stop=1.2, step=0.01, value=1.0, label="Correction Factor"
    )
    return correction, depths, length, roughness, times, widths


@app.cell
def _(length, widths, depths, times, roughness, correction, mo):
    # Display inputs
    mo.vstack([length, widths, depths, times, roughness, correction])
    return


@app.cell
def _(depths, times, widths, correction, length, roughness):
    # Calculate means
    def parse_values(items):
        values = []
        for item in items:
            try:
                val = float(item.value.strip())
                values.append(val)
            except (ValueError, AttributeError):
                pass
        return values
    
    valid_widths = parse_values(widths)
    valid_depths = parse_values(depths)
    valid_times = parse_values(times)
    
    try:
        length_value = float(length.value.strip())
    except (ValueError, AttributeError):
        length_value = 0
    
    avg_width = sum(valid_widths) / len(valid_widths) if valid_widths else 0
    avg_depth = sum(valid_depths) / len(valid_depths) if valid_depths else 0
    avg_time = sum(valid_times) / len(valid_times) if valid_times else 0
    
    # Calculation
    discharge = (avg_width * avg_depth * length_value * roughness.value) / avg_time * correction.value if avg_time != 0 else 0
    discharge_gpm = discharge * 15850.3  # Convert m³/s to gallons per minute

    return avg_depth, avg_time, avg_width, discharge, discharge_gpm



@app.cell
def _(avg_depth, avg_time, avg_width, discharge, discharge_gpm, mo):
    mo.md(f"""
    ## Results

    **Average Width: {avg_width:.3f} m**  
    **Average Depth: {avg_depth:.3f} m**  
    **Average Time: {avg_time:.3f} s**  

    **Discharge Rate: {discharge:.6f} m³/s**  
    **Discharge Rate: {discharge_gpm:.2f} GPM**
    """)
    return


if __name__ == "__main__":
    app.run()
