import streamlit as st
from generator import generate_test_cases, review_story

st.title("AI Test Forge")
st.write("Paste a user story and get ISTQB-style test cases.")

story = st.text_area("User story", height=150)

if st.button("Generate"):
    if not story.strip():
        st.warning("Please enter a user story first.")
    else:
        with st.spinner("Reviewing the story and generating test cases..."):
            try:
                issues = review_story(story)
                test_cases = generate_test_cases(story)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
                st.stop()

        st.subheader("Story review")
        if issues:
            for issue in issues:
                st.warning(
                    f"**{issue['type']}:** \"{issue['quote']}\"\n\n"
                    f"{issue['problem']}\n\n"
                    f"**Ask:** {issue['question']}"
                )
        else:
            st.info("No issues found in this user story.")

        st.subheader("Test cases")
        st.success(f"Generated {len(test_cases)} test case{'s' if len(test_cases) != 1 else ''}")
        st.dataframe(test_cases, column_order=["id", "title", "technique"])

        for tc in test_cases:
            with st.expander(f"{tc['id']} - {tc['title']}"):
                st.write(f"**Technique:** {tc['technique']}")
                st.write("**Steps:**")
                for i, step in enumerate(tc["steps"], start=1):
                    st.write(f"{i}. {step}")
                st.write(f"**Expected result:** {tc['expected_result']}")