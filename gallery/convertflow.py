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
    # Flow Rate Converter

    Convert back and forth between Gallons Per Minute (GPM) and cubic meters per second (m³/s).
    """)
    return


@app.cell
def _(mo):
    # Inputs
    gpm_input = mo.ui.text(
        value="", label="Gallons Per Minute (GPM) to m³/s"
    )
    m3s_input = mo.ui.text(
        value="", label="Cubic Meters per Second (m³/s) to GPM"
    )
    return gpm_input, m3s_input


@app.cell
def _(gpm_input, m3s_input, mo):
    # Display inputs
    mo.vstack([
        mo.md("### Convert GPM to m³/s"),
        gpm_input,
        mo.md("### Convert m³/s to GPM"),
        m3s_input
    ])
    return


@app.cell
def _(gpm_input, m3s_input):
    # Calculations
    try:
        gpm_val = float(gpm_input.value.strip())
        # 1 m3/s = 15850.323 GPM -> 1 GPM = 1 / 15850.323 m3/s
        converted_m3s = gpm_val / 15850.323
    except (ValueError, AttributeError):
        gpm_val = None
        converted_m3s = None

    try:
        m3s_val = float(m3s_input.value.strip())
        converted_gpm = m3s_val * 15850.323
    except (ValueError, AttributeError):
        m3s_val = None
        converted_gpm = None

    return converted_gpm, converted_m3s, gpm_val, m3s_val


@app.cell
def _(converted_gpm, converted_m3s, gpm_val, m3s_val, mo):
    
    results = ["## Results"]
    
    if gpm_val is not None:
        results.append(f"**{gpm_val:.2f} GPM** = **{converted_m3s:.6f} m³/s**")
        
    if m3s_val is not None:
        results.append(f"**{m3s_val:.6f} m³/s** = **{converted_gpm:.2f} GPM**")
        
    if gpm_val is None and m3s_val is None:
        results.append("Enter a value above to see the conversion.")
        
    mo.md("  \n".join(results))
    return results,


if __name__ == "__main__":
    app.run()
