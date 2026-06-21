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
    # Bucket Flow Discharge Calculator

    Calculate volumetric discharge rate using the bucket flow method:
    **Q = V / t**

    Where:
    - Q: Discharge rate (L/s -> m³/s)
    - V: Volume (L)
    - t: Average time (s)
    """)
    return


@app.cell
def _(mo):
    # Inputs
    volume = mo.ui.text(
        value="", label="Volume (L)"
    )
    times = mo.ui.array(
        [mo.ui.text(value="", label=f"Time {i+1} (s)") for i in range(4)],
        label="Times (s) - Enter 4 measurements"
    )
    return times, volume


@app.cell
def _(times, volume, mo):
    # Display inputs
    mo.vstack([volume, times])
    return


@app.cell
def _(times, volume):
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
    
    valid_times = parse_values(times)
    
    try:
        volume_value = float(volume.value.strip())
    except (ValueError, AttributeError):
        volume_value = 0
    
    avg_time = sum(valid_times) / len(valid_times) if valid_times else 0
    
    # Calculation
    # Q (L/s) = Volume (L) / Time (s)
    # Q (m³/s) = Q (L/s) / 1000
    discharge_lps = volume_value / avg_time if avg_time != 0 else 0
    discharge_m3s = discharge_lps / 1000
    discharge_gpm = discharge_m3s * 15850.3  # Convert m³/s to gallons per minute

    return avg_time, discharge_gpm, discharge_lps, discharge_m3s, volume_value


@app.cell
def _(avg_time, discharge_gpm, discharge_m3s, volume_value, mo):
    mo.md(f"""
    ## Results

    **Volume: {volume_value:.2f} L**  
    **Average Time: {avg_time:.3f} s**  

    **Discharge Rate: {discharge_m3s:.6f} m³/s**  
    **Discharge Rate: {discharge_gpm:.2f} GPM**
    """)
    return


if __name__ == "__main__":
    app.run()
