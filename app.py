
import streamlit as st
from recommendation import recommend_careers

st.set_page_config(
    page_title="AI Career Recommendation System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 AI-Based Career Recommendation System")

st.write(
    "Discover suitable career paths based on your skills, "
    "interests and educational background."
)

st.divider()

st.subheader("👨‍🎓 Student Profile")

name = st.text_input("Enter your name")

education = st.selectbox(
    "Select your education",
    [
        "Intermediate",
        "Diploma",
        "B.Tech",
        "BCA",
        "B.Sc",
        "BBA",
        "B.Com",
        "MCA",
        "M.Tech",
        "MBA",
        "Other"
    ]
)

all_skills = [
    "Python", "Java", "C++", "SQL", "HTML", "CSS",
    "JavaScript", "React", "Machine Learning",
    "Deep Learning", "NLP", "Statistics", "Pandas",
    "NumPy", "Networking", "Linux", "AWS", "Azure",
    "Docker", "Cybersecurity", "Ethical Hacking",
    "Excel", "Power BI", "Figma", "Design",
    "Communication", "Problem Solving", "Creativity"
]

all_interests = [
    "Coding",
    "Artificial Intelligence",
    "Data Analysis",
    "Web Development",
    "Cybersecurity",
    "Cloud Computing",
    "Robotics",
    "Business",
    "Research",
    "Design",
    "Technology",
    "Automation"
]

skills = st.multiselect(
    "Select your skills",
    all_skills
)

interests = st.multiselect(
    "Select your interests",
    all_interests
)

st.divider()

if st.button("🚀 Recommend My Career", type="primary"):

    if not name.strip():
        st.warning("Please enter your name.")

    elif not skills and not interests:
        st.warning("Please select at least one skill or interest.")

    else:
        results = recommend_careers(
            skills,
            interests,
            education
        )

        st.success(f"Career analysis completed for {name}!")

        st.header("🏆 Your Top 3 Career Recommendations")

        for index, result in enumerate(results, 1):

            with st.container(border=True):

                st.subheader(
                    f"{index}. {result['career']}"
                )

                st.metric(
                    "Profile Similarity Score",
                    f"{result['score']}%"
                )

                st.write(result["description"])

                st.write(
                    "**Suitable Education:**",
                    result["education"]
                )

                st.write("**Matched Skills:**")

                if result["matched_skills"]:
                    st.write(", ".join(result["matched_skills"]))
                else:
                    st.write("No direct skill matches yet.")

                st.write("**Skills to Improve:**")

                if result["missing_skills"]:
                    st.write(", ".join(result["missing_skills"]))
                else:
                    st.write("No listed skill gaps.")

                st.write("**Recommended Learning Path:**")

                for item in result["learning"]:
                    st.write(f"• {item}")

        st.info(
            "These scores represent text similarity with the "
            "career profiles, not the probability of getting a job."
        )

st.divider()

st.caption(
    "AI-Based Career Recommendation System | Python | "
    "Machine Learning | NLP | Streamlit"
)
