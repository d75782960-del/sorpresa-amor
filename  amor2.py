{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "c65dcfbf-2122-47f9-bfd7-e4199d585961",
   "metadata": {},
   "source": [
    "amor"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2b085afc-88dd-45a7-bd72-e7865262a026",
   "metadata": {},
   "outputs": [],
   "source": [
    "import streamlit as st\n",
    "\n",
    "# Configuramos la página (Título y un icono)\n",
    "st.set_page_config(page_title=\"Pregunta Especial\", page_icon=\"❤️\")\n",
    "\n",
    "# Estilo para que se vea más bonito\n",
    "st.write(\"# --- ¿Una pregunta? ---\")\n",
    "\n",
    "# Usamos un espacio para la respuesta\n",
    "respuesta = st.text_input(\"Escribe tu respuesta aquí (si/no):\").lower()\n",
    "\n",
    "if st.button(\"Enviar\"):\n",
    "    if respuesta == \"si\":\n",
    "        st.balloons() # ¡Esto lanza globos por toda la pantalla! 🎈\n",
    "        st.success(\"¡SABÍA QUE ACEPTARÍAS! ❤️✨\")\n",
    "        # Tu link del GIF de siempre\n",
    "        st.image(\"https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExYTNzbmwzODN4bHh1ZmlyNmFwZGs0dmxzbG9oMjY1MmFiNHhieXVwaiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/DKm3MvQitNcdy/giphy.gif\")\n",
    "    elif respuesta == \"no\":\n",
    "        st.error(\"Respuesta incorrecta... no me agradas ☹️💔\")\n",
    "    elif respuesta != \"\":\n",
    "        st.warning(\"Eso ni siquiera es válido (ಠ_ಠ)\")"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
