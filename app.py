import streamlit as st
import pandas as pd
import plotly.express as px

# 1. भाषा चुनने का बटन
lang = st.radio("Select Language / भाषा चुनें / भाषा निवडा:", ("हिंदी", "मराठी", "English"), horizontal=True)

# 2. तीनों भाषाओं की सेटिंग (नया नाम: Focus On Light Bill Bachat)
if lang == "हिंदी":
    st.title("⚡ फोकस ऑन लाईट बिल बचत (Focus On Light Bill Bachat)")
    sub_head = "अपने घर के उपकरणों का इस्तेमाल चुनें:"
    lbl_fan, lbl_bulb, lbl_fridge = "सीलिंग फैन (75W)", "LED बल्ब (20W)", "फ्रिज (150W)"
    ac_type_txt, lbl_ac = "AC का प्रकार चुनें:", "1.5 Ton AC"
    lbl_pump, lbl_mixer, lbl_wm = "वॉटर पंप (750W)", "मिक्सर (750W)", "वॉशिंग मशीन (500W)"
    hrs_txt, min_txt = "घंटे / दिन", "मिनट / दिन"
    wm_mode_txt, wm_load_txt = "वॉशिंग मशीन समय (मिनट):", "हफ्ते में कितनी बार?"
    daily_txt, unit_txt, bill_txt = "रोज़ की यूनिट", "मासिक यूनिट (30 दिन)", "अनुमानित बिजली बिल"
    chart_head, tip_head = "📊 किस उपकरण से कितनी बिजली खर्च हुई?", "💡 आपके लिए स्मार्ट बचत सुझाव"
    save_msg = "🌟 **बचत का उपाय:** अगर आप **{app}** का इस्तेमाल थोड़ा कम कर दें, तो महीने के लगभग **₹ {saved}** बचा सकते हैं!"
elif lang == "मराठी":
    st.title("⚡ फोकस ऑन लाईट बिल बचत (Focus On Light Bill Bachat)")
    sub_head = "तुमच्या घरातील उपकरणांचा वापर निवडा:"
    lbl_fan, lbl_bulb, lbl_fridge = "सीलिंग फॅन / पंखा (75W)", "LED बल्ब (20W)", "फ्रीज (150W)"
    ac_type_txt, lbl_ac = "AC चा प्रकार निवडा:", "1.5 Ton AC"
    lbl_pump, lbl_mixer, lbl_wm = "वॉटर पंप / मोटर (750W)", "मिक्सर (750W)", "वॉशिंग मशीन (500W)"
    hrs_txt, min_txt = "तास / दिवस", "मिनिटे / दिवस"
    wm_mode_txt, wm_load_txt = "वॉशिंग मशीन वेळ (मिनिटे):", "आठवड्यातून किती वेळा?"
    daily_txt, unit_txt, bill_txt = "दररोजचे युनिट", "मासिक युनिट (30 दिवस)", "अंदाजे वीज बिल"
    chart_head, tip_head = "📊 कोणत्या उपकरणाने किती वीज वापरली?", "💡 तुमच्यासाठी स्मार्ट बचत टिप्स"
    save_msg = "🌟 **बचतीचा उपाय:** जर तुम्ही **{app}** चा वापर थोडा कमी केला, तर महिन्याला अंदाजे **₹ {saved}** वाचवू शकता!"
else:
    st.title("⚡ Focus On Light Bill Bachat")
    sub_head = "Select your home appliance usage:"
    lbl_fan, lbl_bulb, lbl_fridge = "Ceiling Fan (75W)", "LED Bulb (20W)", "Refrigerator (150W)"
    ac_type_txt, lbl_ac = "Select AC Type:", "1.5 Ton AC"
    lbl_pump, lbl_mixer, lbl_wm = "Water Pump (750W)", "Mixer Grinder (750W)", "Washing Machine (500W)"
    hrs_txt, min_txt = "Hours / Day", "Minutes / Day"
    wm_mode_txt, wm_load_txt = "Washing Machine Cycle (Mins):", "Loads per Week"
    daily_txt, unit_txt, bill_txt = "Daily Units", "Monthly Units (30 Days)", "Estimated Bill"
    chart_head, tip_head = "📊 Appliance-wise Electricity Consumption", "💡 Smart Saving Suggestion for You"
    save_msg = "🌟 **Saving Tip:** Reducing **{app}** usage slightly can save you around **₹ {saved}/month**!"

st.subheader(sub_head)

# 3. स्लाइडर इनपुट
col1, col2 = st.columns(2)

with col1:
    fan_hrs = st.slider(f"🌀 {lbl_fan} - {hrs_txt}", 0, 24, 8, 1)
    bulb_hrs = st.slider(f"💡 {lbl_bulb} - {hrs_txt}", 0, 24, 6, 1)
    fridge_hrs = st.slider(f"❄️ {lbl_fridge} - {hrs_txt}", 0, 24, 12, 1)
    ac_type = st.radio(f"🌬️ {ac_type_txt}", ["5-Star Inverter (1500W)", "3-Star / Old (2000W)"], horizontal=True)
    ac_watts = 1500 if "1500W" in ac_type else 2000
    ac_hrs = st.slider(f"{lbl_ac} - {hrs_txt}", 0, 24, 0, 1)

with col2:
    pump_hrs = st.slider(f"🚰 {lbl_pump} - {hrs_txt}", 0, 10, 1, 1)
    mixer_mins = st.slider(f"🥤 {lbl_mixer} - {min_txt}", 0, 30, 5, 1)
    wm_mins = st.radio(f"🧺 {wm_mode_txt}", [37, 45], horizontal=True)
    wm_loads = st.slider(f"🔄 {lbl_wm} - {wm_load_txt}", 0, 14, 2, 1)

# 4. महीने की यूनिट का गणित
fan_units = (75 * fan_hrs * 30) / 1000
bulb_units = (20 * bulb_hrs * 30) / 1000
fridge_units = (150 * fridge_hrs * 30) / 1000
ac_units = (ac_watts * ac_hrs * 30) / 1000
pump_units = (750 * pump_hrs * 30) / 1000
mixer_units = (750 * (mixer_mins / 60) * 30) / 1000
wm_units = (500 * wm_loads * (wm_mins / 60) * (30 / 7)) / 1000

total_units = fan_units + bulb_units + fridge_units + ac_units + pump_units + mixer_units + wm_units

def get_bill(units):
    if units <= 100:
        return units * 6.00
    elif units <= 300:
        return (100 * 6.00) + ((units - 100) * 10.00)
    else:
        return (100 * 6.00) + (200 * 10.00) + ((units - 300) * 13.00)

bill = get_bill(total_units)

# 5. रिज़ल्ट कार्ड्स
st.markdown("---")
res1, res2, res3 = st.columns(3)
res1.metric(f"📅 {daily_txt}", f"{total_units/30:.2f} Units")
res2.metric(f"🔌 {unit_txt}", f"{total_units:.1f} Units")
res3.metric(f"💰 {bill_txt}", f"₹ {bill:,.2f}")

# 6. चार्ट और बचत सुझाव
if total_units > 0:
    st.markdown("---")
    st.subheader(chart_head)
    
    chart_data = pd.DataFrame({
        "Appliance": [lbl_fan, lbl_bulb, lbl_fridge, lbl_ac, lbl_pump, lbl_mixer, lbl_wm],
        "Units": [fan_units, bulb_units, fridge_units, ac_units, pump_units, mixer_units, wm_units]
    })
    
    active_data = chart_data[chart_data["Units"] > 0]
    fig = px.bar(active_data, x="Appliance", y="Units", color="Appliance", text_auto='.1f')
    st.plotly_chart(fig, use_container_width=True)

    st.subheader(tip_head)
    top_row = active_data.sort_values(by="Units", ascending=False).iloc[0]
    
    reduced_units = max(0, total_units - (top_row["Units"] * 0.20))
    money_saved = bill - get_bill(reduced_units)
    
    if money_saved > 0:
        st.success(save_msg.format(app=top_row["Appliance"], saved=f"{money_saved:,.2f}"))

# 7. प्रोफेशनल डेवलपर फुटर (Golden Yellow Name)
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: #FFFFFF; padding: 20px; background-color: #1E293B; border-radius: 12px; border: 1px solid #334155;'>
        <p style='margin: 0; font-size: 18px;'>Developed with ⚡ by <b style='color: #FFD700; font-size: 20px;'>Lalit Mahajan</b></p>
        <p style='margin: 6px 0 0 0; font-size: 14px; color: #CBD5E1;'>Data Scientist & Python Developer | Made for Smart Indian Households 🇮🇳</p>
    </div>
    """,
    unsafe_allow_html=True
)
