import streamlit as nf 
nf.title("Ideal Gas Law Calculator") 
R = 0.082057  # L*atm/(mol*K) 

n = nf.number_input("Moles (mol)", 0.1, 10.0, 1.0) 
T = nf.slider("Temperature (K)", 200, 500, 298) 
V = nf.slider("Volume (L)", 1.0, 50.0, 24.5) 

P = n * R * T / V 
nf.metric("Pressure", f"{P:.2f} atm") 
nf.latex(r"P = \frac{nRT}{V}")
