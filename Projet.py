import streamlit as st

st.header(":blue[Projet Réalisé]")
st.markdown("""----""")

st.subheader(":green[Les pépites de Sasha]")
st.image("les pépites .jpeg", width=300)


st.subheader(":green[Objectif du projet]")
st.markdown("""Développer une activité de transformation agroalimentaire visant à proposer des produits alimentaires de qualité, accessibles et nutritifs, tout en valorisant les matières premières locales. À travers “Les pépites de Sasha”, l’objectif est également de promouvoir une alimentation saine, de répondre aux besoins des consommateurs et de développer des compétences entrepreneuriales dans le domaine agroalimentaire.""")
st.markdown("""----------------------""")

st.header("Réalisations:")
st.subheader("Produits dérivés de la banane")
st.write("Thiakry banane")
st.write("Chips banane")
st.markdown("""----------------------""")
st.subheader("Produits à base de Coco") 
st.write(" Coco au Lait")
st.write("Coco Gingembre")
st.write("Coco Menthe")
st.write("Coco Fraise,etc")
st.markdown("""----------------------""")   
st.subheader("Produits à base de Bouye (Pain de singe)")
st.write("Poudre de bouye")
st.write("bouye carré")
st.markdown("""----------------------""")
st.subheader("Produits séchés")
st.write("Mangues séchées")
st.write("Oranges séchées")
st.write("Ananas Séchés, etc")
st.markdown("""----------------------""")
st.subheader("Confitures")
st.write("Madd")
st.write("Mangues")
st.write("Piment")
st.markdown("""----------------------""")
st.write("Huile de Palm")
st.write("Jus de Citron")
st.markdown("""----------------------""")
st.subheader("Jus locaux")
st.write("Bouye")
st.write("Bissap")
st.write("Tamarin,etc")
col1, col2, col3 = st.columns(3)
with col1:
    st.image("produits.jpeg",width=300)
with col2:
    st.video("produit.mp4",width=300)
with col3:
    st.video("Vidéo.mp4",width=300)




with st.sidebar:
    st.subheader("Contact")
    st.write("Email: natachasabinethiaw@gmail.com")
    st.markdown("""----------------------""")
    st.write("Pour toutes vos commandes, contactez nous par email")
        