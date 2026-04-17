import streamlit as st
from api_calling import note_generator,audio_trancription,quiz_generator
from PIL import Image

#title
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note Summary and Quiz")
st.divider()

with st.sidebar:
    st.header("Controls")
    #Image
    image=st.file_uploader("Upload the photos of your note",
                     type=['jpg','png','jpeg'],
                     accept_multiple_files=True)
    
    pil_image = []
    for img in image:
        pil_img = Image.open(img)
        pil_image.append(pil_img)

    if image:
        if len(image)>3:
            st.error("Upload at max 3 photos")
        else:
            st.subheader("Uploaded Images")
            col = st.columns(len(image))
            

            for i,img in enumerate(image):
                with col[i]:
                    st.image(img)
    
    #difficulty
    selected_option=st.selectbox("Enter the difficulty of Quiz",
                 ("Easy","Medium","Hard"),
                 index=None
                 )
    
    if selected_option=="Easy":
        st.markdown(f"You selected :green[**{selected_option}**] as difficulty of your quiz")
    elif selected_option=="Medium":
        st.markdown(f"You selected :orange[**{selected_option}**] as difficulty of your quiz")
    elif selected_option=="Hard":
        st.markdown(f"You selected :red[**{selected_option}**] as difficulty of your quiz")
    
    pressed=st.button("Click the button to initiate AI",type="primary")


if pressed:
    if not image:
        st.error("You must upload minimum 1 image")
    if not selected_option:
        st.error("You must select a difficulty")

    if image and selected_option:
        # Note
        with st.container(border=True):
            st.subheader("Your Note")

            with st.spinner("AI is generating notes for you"):
                generated_notes=note_generator(pil_image)
                st.markdown(generated_notes) 
           


        # Audio Transcript
        with st.container(border=True):
            st.subheader("Audio Transcription")

            with st.spinner("Ai is generating audio for you"):
                # clearing markdown
                generated_notes=generated_notes.replace("#","")
                generated_notes=generated_notes.replace("*","")
                generated_notes=generated_notes.replace("-","")
                generated_notes=generated_notes.replace("`","")
                generated_notes=generated_notes.replace(",","")
        
                # this part is replaced by API call
                audio_trancript = audio_trancription(generated_notes)
                st.audio(audio_trancript)


        # Quiz
        with st.container(border=True):
            if selected_option=="Hard":
                st.subheader(f"Quiz (:red[**{selected_option}**])")
            elif selected_option=="Medium":
                st.subheader(f"Quiz (:orange[**{selected_option}**])")
            elif selected_option=="Easy":
                st.subheader(f"Quiz (:green[**{selected_option}**])")

            with st.spinner("AI is generating quizes"):
                # this part is replaced by API call
                quizes=quiz_generator(pil_image,selected_option)
                st.markdown(quizes)
             
    