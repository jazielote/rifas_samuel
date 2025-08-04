import streamlit as st # importando streamlit
import random # importando random para el sorteo

#Inicializando los estados de sesion necesarios

if "mostrar" not in st.session_state: 
    st.session_state.mostrar = False
    
if 'participantes' not in st.session_state:
    

    st.session_state.participantes = [
        {
            "numero": 1,
            "nombre": "Juan Pérez",
            "telefono": "0424-7537350",
        },
        {
            "numero": 2,
            "nombre": "María González",
            "telefono": "0412-5551234",
        },
        {
            "numero": 3,
            "nombre": "Carlos Rodríguez",
            "telefono": "0416-7894561",
        },
        {
            "numero": 4,
            "nombre": "Ana López",
            "telefono": "0426-3216547",
        },
        {
            "numero": 5,
            "nombre": "Luis Martínez",
            "telefono": "0414-9873216",
        },
        {
            "numero": 6,
            "nombre": "Sofía Hernández",
            "telefono": "0424-1472583",
        },
        {
            "numero": 7,
            "nombre": "Pedro García",
            "telefono": "0412-3692581",
        },
        {
            "numero": 8,
            "nombre": "Laura Díaz",
            "telefono": "0416-5826937",
        },
        {
            "numero": 9,
            "nombre": "Jorge Sánchez",
            "telefono": "0426-7418529",
        },
        {
            "numero": 10,
            "nombre": "Isabel Torres",
            "telefono": "0414-9638527",
        },
        {
            "numero": 11,
            "nombre": "Miguel Ramírez",
            "telefono": "0424-1593574",
        },
        {
            "numero": 12,
            "nombre": "Elena Castro",
            "telefono": "0412-7531598",
        },
        {
            "numero": 13,
            "nombre": "Ricardo Mendoza",
            "telefono": "0416-4862753",
        },
        {
            "numero": 14,
            "nombre": "Patricia Rojas",
            "telefono": "0426-3219876",
        },
        {
            "numero": 15,
            "nombre": "Fernando Vargas",
            "telefono": "0414-6541239",
        },
        {
            "numero": 16,
            "nombre": "Daniela Morales",
            "telefono": "0424-9874563",
        },
        {
            "numero": 17,
            "nombre": "Roberto Peña",
            "telefono": "0412-2583691",
        },
        {
            "numero": 18,
            "nombre": "Carmen Silva",
            "telefono": "0416-1479632",
        },
        {
            "numero": 19,
            "nombre": "Alejandro Jiménez",
            "telefono": "0426-3691478",
        },
        {
            "numero": 20,
            "nombre": "Valentina Ríos",
            "telefono": "0414-5826147",
        }
    ]

#Funcion para mostrar formulario para añadir participantes

def anadir_participantes():
    st.title("Añadir participantes")
    
    nombre = st.text_input("Nombre")
    
    telefono = st.text_input("Telefono")
    
    if st.button("Añadir"):
        #Añadir participantes
        st.session_state.participantes.append({
            "numero": len(st.session_state.participantes) + 1,
            "nombre": nombre,
            "telefono": telefono,
        })
        
        #Ocultar el formulario
        
        st.session_state.mostrar = False

#Funcion inicial del sorteo

def main ():
    #Lo que se muestra al inicio
    st.title("Rifa impresionante")
    if st.button("Rifar"):
        #Logica de la rifa
        ganador = random.choice(st.session_state.participantes)
        st.text(f"El ganador es {ganador["nombre"]} con el numero {ganador["numero"]} su telefono es: {ganador["telefono"]}")
    #Llamar a la funcion anadir_participante()
    if st.button("Añadir participante"):
        st.session_state.mostrar = not st.session_state.mostrar
    #Aplicar un estado booleano para evitar que el formulario se cierre
    if st.session_state.mostrar:
        anadir_participantes()
    #Mostrar los participantes
    if st.button("Ver lista de participantes"):
        for participante in st.session_state.participantes:
            st.text(f"{participante['numero']} - {participante['nombre']} - {participante['telefono']}")

#iniciar el programa
if __name__ == "__main__":
    main()