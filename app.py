import streamlit as st
import base64

# --- CONFIGURATION & STYLING ---
st.set_page_config(page_title="ProResume Builder", page_icon="📄", layout="wide")

# Custom CSS for the UI (Dark mode friendly)
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #FF4B4B;
        color: white;
    }
    .stTextInput>div>div>input {
        color: #333;
    }
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- SESSION STATE MANAGEMENT (For Multi-page Form) ---
if 'step' not in st.session_state:
    st.session_state.step = 1
if 'education_count' not in st.session_state:
    st.session_state.education_count = 1
if 'project_count' not in st.session_state:
    st.session_state.project_count = 1

# --- FUNCTIONS ---

def next_step():
    st.session_state.step += 1

def prev_step():
    st.session_state.step -= 1

def generate_html(data, theme_color, font_choice, template_choice):
    # Font mapping
    font_family = "Arial, sans-serif"
    if font_choice == "Serif": font_family = "'Georgia', serif"
    elif font_choice == "Monospace": font_family = "'Courier New', monospace"
    elif font_choice == "Modern": font_family = "'Helvetica Neue', Helvetica, Arial, sans-serif"

    # Template Logic (Simple vs Modern)
    header_style = f"background-color: {theme_color}; color: white; padding: 20px; text-align: center;"
    if template_choice == "Minimalist":
        header_style = f"border-bottom: 3px solid {theme_color}; color: #333; padding-bottom: 10px;"

    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{data['name']} Resume</title>
        <style>
            body {{ font-family: {font_family}; line-height: 1.6; color: #333; max-width: 800px; margin: auto; padding: 20px; }}
            .header {{ {header_style} }}
            h1 {{ margin: 0; font-size: 32px; }}
            .contact-info {{ font-size: 14px; margin-top: 10px; }}
            .section-title {{ color: {theme_color}; border-bottom: 2px solid {theme_color}; margin-top: 25px; text-transform: uppercase; font-weight: bold; font-size: 18px; }}
            .job-title {{ font-weight: bold; font-size: 16px; margin-top: 10px; }}
            .company, .date {{ color: #666; font-size: 14px; }}
            .skills-grid {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 10px; }}
            .skill-tag {{ background-color: {theme_color}20; color: {theme_color}; padding: 5px 10px; border-radius: 5px; font-size: 14px; font-weight: bold; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>{data['name']}</h1>
            <div class="contact-info">
                {data['email']} | {data['phone']} | {data['location']} <br>
                <a href="{data['linkedin']}" style="color: inherit;">LinkedIn Profile</a>
            </div>
        </div>

        <div class="content">
            <div class="section-title">Professional Summary</div>
            <p>{data['summary']}</p>

            <div class="section-title">Key Skills</div>
            <div class="skills-grid">
                {''.join([f'<span class="skill-tag">{skill.strip()}</span>' for skill in data['skills'].split(',') if skill])}
            </div>

            <div class="section-title">Education</div>
            {data['education_html']}

            <div class="section-title">Projects</div>
            {data['project_html']}
            
            <div class="section-title">Hobbies</div>
            <p>{data['hobbies']}</p>
        </div>
        
        <script>
            // Auto-print prompt
            window.onload = function() {{ window.print(); }}
        </script>
    </body>
    </html>
    """
    return html_content

# --- SIDEBAR SETTINGS ---
with st.sidebar:
    st.title("🎨 Design Studio")
    st.write("Customize your resume look:")
    
    theme_color = st.color_picker("Pick Accent Color", "#007BFF")
    font_choice = st.selectbox("Select Font", ["Sans-Serif", "Serif", "Monospace", "Modern"])
    template_choice = st.selectbox("Select Template", ["Professional", "Minimalist"])
    
    st.info("💡 **Tip:** Use the 'Next' buttons to move through the resume wizard.")

# --- MAIN APP LOGIC ---

st.title("🚀 Perfect Fresher Resume Maker")

# Progress Bar
st.progress(st.session_state.step / 4)

# STEP 1: PERSONAL DETAILS
if st.session_state.step == 1:
    st.subheader("Step 1: Personal Information")
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name", placeholder="John Doe")
        email = st.text_input("Professional Email", placeholder="john.doe@example.com")
        phone = st.text_input("Phone Number", placeholder="+1 234 567 890")
    with col2:
        location = st.text_input("Current Location", placeholder="New York, USA")
        linkedin = st.text_input("LinkedIn Profile URL")
        website = st.text_input("Portfolio/Website (Optional)")

    summary = st.text_area("Professional Summary / Objective", placeholder="A motivated fresher seeking...", height=150)
    
    # Store in session state
    st.session_state.data_step1 = {
        "name": name, "email": email, "phone": phone, 
        "location": location, "linkedin": linkedin, "summary": summary
    }
    
    st.button("Next: Education & Skills ➡️", on_click=next_step)

# STEP 2: SKILLS & EDUCATION
elif st.session_state.step == 2:
    st.subheader("Step 2: Skills & Education")
    
    st.markdown("### 🛠 Key Skills")
    skills = st.text_area("Enter skills separated by commas", placeholder="Python, Data Analysis, Teamwork, Communication")
    st.session_state.skills = skills

    st.markdown("### 🎓 Education")
    
    education_data = []
    for i in range(st.session_state.education_count):
        st.markdown(f"**Degree #{i+1}**")
        c1, c2 = st.columns(2)
        deg = c1.text_input(f"Degree Title {i+1}", placeholder="B.Tech in Computer Science")
        uni = c2.text_input(f"University/College {i+1}")
        year = st.text_input(f"Year of Passing {i+1}", placeholder="2024")
        education_data.append(f"<div class='job-title'>{deg}</div><div class='company'>{uni} | {year}</div>")
        st.markdown("---")
    
    col_add, col_rem = st.columns([1, 4])
    if col_add.button("➕ Add Degree"):
        st.session_state.education_count += 1
        st.rerun() # Refresh to show new field

    st.session_state.education_html = "".join(education_data)
    
    c_back, c_next = st.columns(2)
    c_back.button("⬅️ Back", on_click=prev_step)
    c_next.button("Next: Projects ➡️", on_click=next_step)

# STEP 3: PROJECTS & HOBBIES
elif st.session_state.step == 3:
    st.subheader("Step 3: Projects & Hobbies")
    
    st.markdown("### 💻 Projects")
    project_data = []
    for i in range(st.session_state.project_count):
        st.markdown(f"**Project #{i+1}**")
        p_name = st.text_input(f"Project Name {i+1}")
        p_desc = st.text_area(f"Description {i+1}", placeholder="Describe what you built and tech used.")
        project_data.append(f"<div class='job-title'>{p_name}</div><div class='company'>{p_desc}</div>")
        st.markdown("---")

    if st.button("➕ Add Project"):
        st.session_state.project_count += 1
        st.rerun()
        
    st.session_state.project_html = "".join(project_data)

    st.markdown("### 🎨 Hobbies")
    hobbies = st.text_input("Hobbies/Interests", placeholder="Reading, Photography, Traveling")
    st.session_state.hobbies = hobbies

    c_back, c_next = st.columns(2)
    c_back.button("⬅️ Back", on_click=prev_step)
    c_next.button("Finish & Preview ➡️", on_click=next_step)

# STEP 4: PREVIEW & DOWNLOAD
elif st.session_state.step == 4:
    st.balloons()
    st.subheader("🎉 Your Resume is Ready!")
    
    # Combine all data
    full_data = {
        **st.session_state.data_step1,
        "skills": st.session_state.skills,
        "education_html": st.session_state.education_html,
        "project_html": st.session_state.project_html,
        "hobbies": st.session_state.hobbies
    }
    
    # Generate HTML
    html_resume = generate_html(full_data, theme_color, font_choice, template_choice)
    
    # Display Preview
    st.markdown("### Live Preview")
    st.components.v1.html(html_resume, height=800, scrolling=True)
    
    # Download Button
    st.markdown("### 📥 Download Options")
    b64 = base64.b64encode(html_resume.encode()).decode()
    href = f'<a href="data:text/html;base64,{b64}" download="resume.html" style="text-decoration:none; background-color: #4CAF50; color: white; padding: 10px 20px; border-radius: 5px; font-weight:bold;">Download Resume (HTML)</a>'
    st.markdown(href, unsafe_allow_html=True)
    
    st.info("💡 **How to save as PDF:** Download the HTML file, open it in your browser, Right Click -> Print -> **Save as PDF**.")
    
    if st.button("⬅️ Edit Resume"):
        st.session_state.step = 1