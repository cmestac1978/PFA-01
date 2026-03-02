import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
            
#declaremos función            
def clasificar_variables(dataframe):
    numericas = dataframe.select_dtypes(include=["int64", "float64"]).columns.tolist()
    categoricas = dataframe.select_dtypes(include=["object", "category"]).columns.tolist()
    
    return {
        "numericas": numericas,
        "categoricas": categoricas,
        "conteo_numericas": len(numericas),
        "conteo_categoricas": len(categoricas)
    }            

#definimos las sub-rutinas
def proceso_a():
    st.header("Home")
    st.title("Home")
    st.write("Proyecto   : Python Analytics")
    st.write("             Usaremos en nuestro caso la tabla BankMarketing.csv")
    st.write("Estudiante : Carlos Mesta Castro")
    st.write("Curso      : Python Analytics")
    st.write("Año        : 2026")
    st.write("Descripción: Poner en práctica lo aprendido a travéz de las sesiones")
    st.write("             para cada uno de los puntos revisados en Data Sets")
    st.write("DataSet    : Contiene datos acerca de campañas de Marketing ")
    st.write("Utilizamos : Streamlit, Librerias tales como Panda, Numpy, Matplotlib")

def proceso_b():
#------------------------------
#Carga de Dataset
#------------------------------

    st.title("Carga de DataSet")
    ruta_archivo = st.file_uploader("Seleccione Archivo (BankMarketing)", type="csv")
    if ruta_archivo is not None:
        #importante indicar separador, sino toma todo como una sola columna
        df = pd.read_csv(ruta_archivo, sep=";")
        st.session_state.df = df   # Guardamos en memoria contenido del archivo
        st.success("Archivo cargado correctamente")
        st.dataframe(df.head(50))
        #dimensiones
        filas, columnas = df.shape
        st.subheader("Dimensiones del dataset")
        st.write(f"Filas: {filas}")
        st.write(f"Columnas: {columnas}")

def proceso_1():
#-----------------------------
#Datos Generales
#-----------------------------    
    import io

    if st.session_state.df is not None:
        df = st.session_state.df

        st.subheader("1-Información general del dataset")

        # 🔹 Capturar df.info()
        buffer = io.StringIO()
        df.info(buf=buffer)
        info_str = buffer.getvalue()
        st.text(info_str)

        # 🔹 Tipos de datos
        st.subheader("Tipos de datos")
        st.dataframe(df.dtypes.reset_index().rename(columns={
            "index": "Columna",
            0: "Tipo de dato"
        }))

        # 🔹 Conteo de valores nulos
        st.subheader("Conteo de valores nulos")
        st.dataframe(df.isnull().sum().reset_index().rename(columns={
            "index": "Columna",
            0: "Valores nulos"
        }))
    else:
            st.info("No hay DataSet con información")
        
def proceso_2():
    if st.session_state.df is not None:
    
        df = st.session_state.df
        
        st.subheader("2-Identificación de Variables Numéricas y Categóricas")
        
        #usamos función "clasificar_variables"
        resultado = clasificar_variables(df)
        
        # 🔹 Variables numéricas
        st.write("### Variables Numéricas")
        st.write(resultado["numericas"])
        st.write(f"Total variables numéricas: {resultado['conteo_numericas']}")
        
        # 🔹 Variables categóricas
        st.write("### Variables Categóricas")
        st.write(resultado["categoricas"])
        st.write(f"Total variables categóricas: {resultado['conteo_categoricas']}")
    else:
            st.info("No hay DataSet con información")
        
def proceso_3():
    if st.session_state.df is not None:
    
        df = st.session_state.df
    
        st.subheader("3-Estadísticas Descriptivas (.describe())")
    
        descripcion = df.describe()
        st.dataframe(descripcion)
    else:
            st.info("No hay DataSet con información")
    
def proceso_4():
# -------------------------------------------------
# Conteo, Visualización y Discusión
# -------------------------------------------------

    if st.session_state.df is not None:

        df = st.session_state.df

        st.header("4-Análisis de valores faltantes")

        # 🔹 Variables categóricas
        categoricas = df.select_dtypes(exclude="number").columns

        for col in categoricas:
            st.subheader(f"Variable: {col}")

            # Conteo
            conteo = df[col].value_counts()
            st.write("Conteo de frecuencias:")
            st.dataframe(conteo)

            # Visualización simple
            st.write("Visualización:")
            st.bar_chart(conteo)

            # Discusión breve
            categoria_mayor = conteo.idxmax()
            frecuencia_mayor = conteo.max()

            st.markdown("**Discusión breve:**")
            st.write(
                f"La categoría más frecuente es '{categoria_mayor}' "
                f"con {frecuencia_mayor} registros, lo que indica que "
                f"es la categoría predominante en esta variable."
            )

            st.write("---")
    else:
            st.info("No hay DataSet con información")

def proceso_5():
 
    # -------------------------------------------------
    # Distribución de Variables Numéricas
    # -------------------------------------------------

    if st.session_state.df is not None:

        df = st.session_state.df

        st.header("5-Distribución de Variables Numéricas")

        #filtro numéricas
        numericas = df.select_dtypes(include="number").columns

        for col in numericas:

            st.subheader(f"Histograma de {col}")

            # Crear figura
            fig, ax = plt.subplots()

            ax.hist(df[col].dropna(), bins=20)
            ax.set_xlabel(col)
            ax.set_ylabel("Frecuencia")
            ax.set_title(f"Distribución de {col}")

            st.pyplot(fig)

            # 🔎 Interpretación visual básica
            media = df[col].mean()
            mediana = df[col].median()

            st.markdown("**Interpretación visual:**")

            if media > mediana:
                st.write(
                    "La media es mayor que la mediana, lo que sugiere "
                    "posible sesgo hacia la derecha."
                )
            elif media < mediana:
                st.write(
                    "La media es menor que la mediana, lo que sugiere "
                    "posible sesgo hacia la izquierda."
                )
            else:
                st.write(
                    "La media y la mediana son similares, lo que sugiere "
                    "una distribución aproximadamente simétrica."
                )

            st.write("---")
    else:
            st.info("No hay DataSet con información")

def proceso_6():
    

# -------------------------------------------------
# Análisis de Variables Categóricas
# -------------------------------------------------

    if st.session_state.df is not None:

        df = st.session_state.df

        st.header("6-Análisis de Variables Categóricas")

        categoricas = df.select_dtypes(exclude="number").columns

        for col in categoricas:

            st.subheader(f"Variable: {col}")

            # 🔹 Conteos
            conteo = df[col].value_counts()
            st.write("Conteo:")
            st.dataframe(conteo)

            # 🔹 Proporciones
            proporciones = df[col].value_counts(normalize=True) * 100
            st.write("Proporciones (%):")
            st.dataframe(proporciones.round(2))

            # 🔹 Gráfico de barras con Matplotlib
            fig, ax = plt.subplots()
            ax.bar(conteo.index.astype(str), conteo.values)
            ax.set_xlabel(col)
            ax.set_ylabel("Frecuencia")
            ax.set_title(f"Distribución de {col}")
            plt.xticks(rotation=45)

            st.pyplot(fig)

            # 🔹 Interpretación breve automática
            categoria_mayor = conteo.idxmax()
            porcentaje_mayor = proporciones.max()

            st.markdown("**Interpretación breve:**")
            st.write(
                f"La categoría predominante es '{categoria_mayor}', "
                f"representando aproximadamente el {porcentaje_mayor:.2f}% del total."
            )

            st.write("---")
    else:
            st.info("No hay DataSet con información")

def proceso_7():
# -------------------------------------------------
# Ítem 7: Análisis Bivariado
# -------------------------------------------------

    if st.session_state.df is not None:

        df = st.session_state.df

        st.header("7-Análisis Bivariado (Numérico vs Categórico)")

        # Definir variable categórica objetivo
        variable_objetivo = "y"

        # Variables numéricas a analizar
        variables_numericas = ["age", "duration"]

        for col in variables_numericas:

            if col in df.columns and variable_objetivo in df.columns:

                st.subheader(f"{col} vs {variable_objetivo}")

                # 🔹 Promedio por categoría
                promedio = df.groupby(variable_objetivo)[col].mean()
                st.write("Promedio por categoría:")
                st.dataframe(promedio)

                # 🔹 Boxplot
                fig, ax = plt.subplots()

                df.boxplot(column=col, by=variable_objetivo, ax=ax)

                ax.set_title(f"{col} según {variable_objetivo}")
                ax.set_ylabel(col)

                plt.suptitle("")  # Quitar título automático
                st.pyplot(fig)

                # 🔹 Interpretación automática
                st.markdown("**Interpretación:**")

                categoria_mayor = promedio.idxmax()
                valor_mayor = promedio.max()

                st.write(
                    f"La categoría '{categoria_mayor}' presenta mayor promedio "
                    f"de {col} ({valor_mayor:.2f}), lo que sugiere que esta variable "
                    f"podría estar asociada con el resultado."
                )

                st.write("---")
    else:
            st.info("No hay DataSet con información")

def proceso_8():
# -------------------------------------------------
# Análisis Bivariado: Categórico vs Categórico
# -------------------------------------------------

    if st.session_state.df is not None:

        df = st.session_state.df

        st.header("8-Análisis Bivariado (Categórico vs Categórico)")

        variables = ["education", "contact"]
        variable_objetivo = "y"

        for var in variables:

            if var in df.columns and variable_objetivo in df.columns:

                st.subheader(f"{var} vs {variable_objetivo}")

                # 🔹 Tabla de contingencia
                tabla = pd.crosstab(df[var], df[variable_objetivo])
                st.write("Tabla de contingencia:")
                st.dataframe(tabla)

                # 🔹 Proporciones por fila
                proporciones = pd.crosstab(df[var], df[variable_objetivo], normalize="index") * 100
                st.write("Proporciones (% por categoría):")
                st.dataframe(proporciones.round(2))

                # 🔹 Gráfico de barras
                fig, ax = plt.subplots()
                proporciones.plot(kind="bar", ax=ax)
                ax.set_ylabel("Porcentaje")
                ax.set_title(f"{var} vs {variable_objetivo}")
                plt.xticks(rotation=45)

                st.pyplot(fig)

                # 🔹 Interpretación automática
                st.markdown("**Interpretación:**")

                categoria_mayor = proporciones["yes"].idxmax() if "yes" in proporciones.columns else None

                if categoria_mayor:
                    porcentaje_mayor = proporciones["yes"].max()
                    st.write(
                        f"La categoría '{categoria_mayor}' presenta el mayor porcentaje "
                        f"de respuestas positivas (yes) con aproximadamente "
                        f"{porcentaje_mayor:.2f}%."
                    )
                else:
                    st.write("Se observa la distribución proporcional entre categorías.")

                st.write("---")
    else:
            st.info("No hay DataSet con información")

def proceso_9():
# -------------------------------------------------
# Análisis Dinámico con Parámetros del Usuario
# -------------------------------------------------

    if st.session_state.df is not None:

        df = st.session_state.df

        st.header("9-Análisis Dinámico Personalizado")

        # 🔹 Selección de variable categórica
        variable_categorica = st.selectbox(
            "Seleccione una variable categórica:",
            df.select_dtypes(exclude="number").columns
        )

        # 🔹 Selección múltiple de variables numéricas
        variables_numericas = st.multiselect(
            "Seleccione una o más variables numéricas:",
            df.select_dtypes(include="number").columns
        )

        # -------------------------------------------------
        # Análisis según selección
        # -------------------------------------------------

        if variable_categorica and variables_numericas:

            for col in variables_numericas:

                st.subheader(f"{col} vs {variable_categorica}")

                # Promedio por categoría
                promedio = df.groupby(variable_categorica)[col].mean()
                st.write("Promedio por categoría:")
                st.dataframe(promedio)

                # Gráfico dinámico
                st.bar_chart(promedio)

                # Interpretación automática
                categoria_mayor = promedio.idxmax()
                valor_mayor = promedio.max()

                st.markdown("**Interpretación:**")
                st.write(
                    f"La categoría '{categoria_mayor}' presenta el mayor promedio "
                    f"de {col} ({valor_mayor:.2f}). Esto puede indicar una posible "
                    f"relación entre estas variables."
                )

                st.write("---")

        else:
            st.info("Seleccione al menos una variable numérica y una categórica.")
    else:
            st.info("No hay DataSet con información")

def proceso_10():
#-------------------------------------------------
#Visualización resumen
#Insights principales derivados del EDA
#-------------------------------------------------
 
    if st.session_state.df is not None:

        df = st.session_state.df
        st.subheader("Resumen general del dataset")

        st.write("Dimensiones del dataset:")
        st.write(df.shape)

        st.write("Tipos de datos:")
        st.write(df.dtypes)

        st.write("Estadísticas descriptivas:")
        st.write(df.describe())

        st.write("Valores nulos:")
        st.write(df.isnull().sum())
        
        
        st.subheader("Distribución de edades")
        fig, ax = plt.subplots()
        df["age"].hist(bins=20, ax=ax)
        st.pyplot(fig)
        
        st.subheader("Contactos por mes")
        fig, ax = plt.subplots()
        df["month"].value_counts().plot(kind="bar", ax=ax)
        st.pyplot(fig)
        
        st.markdown("## 🧠 Insights principales")

        st.markdown("""
        - La mayoría de clientes están entre 30 y 45 años.
        - El mes con mayor actividad suele ser mayo.
        """)

        
    else:
            st.info("No hay DataSet con información")
    
#----------------------------
# ----- MENÚ PRINCIPAL -----
#----------------------------

st.sidebar.title("Menú Principal-Carlos Mesta Castro")
st.sidebar.image("Logo.png", width=150)

if "df" not in st.session_state:
    st.session_state.df = None

opcion = st.sidebar.selectbox(
    "Selecciona una opción:",
    ["Home", "Carga DataSet" , "Analisis 1", "Analisis 2", "Analisis 3" ,"Analisis 4" , "Analisis 5", "Analisis 6", "Analisis 7" ,"Analisis 8", "Analisis 9", "Analisis 10" ] ,
     index=None,  # no selecciona nada por defecto
     placeholder="Por favor eligir una opción..." #Mensaje para el usuario
)

if opcion is not None:
    
    if opcion == "Home":
        proceso_a()
    elif opcion == "Carga DataSet":
        proceso_b()
    elif opcion == "Analisis 1":
        proceso_1()
    elif opcion == "Analisis 2":
        proceso_2()
    elif opcion == "Analisis 3":
        proceso_3()
    elif opcion == "Analisis 4":
        proceso_4()
    elif opcion == "Analisis 5":
        proceso_5()
    elif opcion == "Analisis 6":
        proceso_6()
    elif opcion == "Analisis 7":
        proceso_7()
    elif opcion == "Analisis 8":
        proceso_8()
    elif opcion == "Analisis 9":
        proceso_9()
    elif opcion == "Analisis 10":
        proceso_10()
        
