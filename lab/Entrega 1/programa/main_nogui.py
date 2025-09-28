# PROGRAMA MODA CIRCULAR
# GRUPO 1 | L-8
# Integrantes del equipo:
# - Andrea Aponte
# - Aline Azocar
# - Isidora Cortés
# - Juan Mardones
# - Christell Orellana
# - Nicolás Valdés
# Profesor:
# - César Rivera
# Ayudante:
# - Wladimir Durán
#
############################
# "EcoEnlace Circular"
############################
# INFORMACIÓN GENERAL SOBRE EL CÓDIGO
#####################################
# Los bloques try a lo largo de los menús del programa, son para evitar problemas al ingresar elementos que puedan romper el programa en alguna de las comprobaciones de if-elif-else que están contenidas dentro.
# Un ejemplo de esto, que sucedió mientras se probaba el código, era que al escribir ¹ (uno superíndice) y después eliminarlo, al ingresar luego un número válido el programa terminaba de golpe.
  # En caso de que eso suceda, la excepción ValueError hará que se repita la función en vez de que el programa se cierre repentinamente para el usuario, llevándolo a que reingrese una entrada válida para que el programa continúe.
# Esto se complementa además con los else dentro de los mismos try.
#
#################################
# LISTADO DE FUNCIONES DEFINIDAS
###################################
# - limpiar_pantalla(): limpia la pantalla cuando se ejecuta un nuevo menú para mantener el orden.
# - salida(): muestra un mensaje de salida por 1.2 segundos y cierra el programa automáticamente.
# - sub_1(): contiene el submenú de empresas adheridas, además de funciones necesarias para implementar cosas como mostrar una breve descripción y abrir enlaces de cada una de las empresas, por separado.
# - ecocitex(): contiene la información de la empresa ecocitex.
# - rentucloset(): contiene la información de la empresa renueva tu clóset.
# - vestua(): contiene la información de la empresa vestua.
# - nostalgic(): contiene la información de la empresa nostalgic.
# - parisrxr(): contiene la información de la empresa paris ropa x ropa.
# - hym(): contiene la información de la empresa h&m.
# - sub_2(): contiene una breve descripción de nuestro proyecto.
# - sub _3(): submenú que contiene tanto el código para ejecutarlas, como las subfunciones del formulario de inscripción.
# - preguntaX(): contiene la pregunta X.
# - correoyfinal(): contiene el submenú de la parte final del formulario de inscripción donde se solicita un supuesto código de contacto luego de responder las preguntas previas.
# - sub_4(): contiene el submenú de extras, donde (aún no disponible) hay información y links útiles relacionados con la moda circular.
# - run(): contiene el menú principal y deriva a todos los demás submenús (directa o indirectamente).
##############################################################
################################
###

### CÓDIGO ###

# Módulos importados
import os  # Lo utilizamos para saber el sistema donde se ejecuta el código y poder limpiar la pantalla cuando corren los menús
import sys  # Lo utilizamos para poder salir del programa en la función de salida
import time  # Lo utilizamos para las pausas de salida y en el formulario
import webbrowser  # Lo utilizamos para abrir páginas web en el navegador
import ctypes  # Lo utilizamos para cambiar el título de la consola cuando el programa es ejecutado en Windows


# Este bloque obtiene el sistema operativo donde se ejecuta el código y cambia el nombre de la ventana de la consola al de nuestro programa
if sys.platform.startswith("win32"):  # En el caso de Windows
  ctypes.windll.kernel32.SetConsoleTitleW("EcoEnlace Circular v1.0")
elif sys.platform.startswith("linux"):  # En el caso de Linux
  sys.stdout.write(f"\nx1b]2;EcoEnlace Circular v1.0\x07")


# Función para limpiar la pantalla luego de los cambios de menús
def limpiar_pantalla():
  # Proceso: Se obtiene el sistema donde se ejecuta el código para saber qué comando usar al momento de limpiar la pantalla de la consola.
  # Salida: Se limpia la pantalla de la consola cuando es invocada.
  
  if os.name == "nt":  # En el caso de Windows
    os.system("cls")
  else: # En el caso de Linux
    os.system("clear")

# Función para la salida del programa
def salida():
  # Proceso: Se muestran los mensajes de salida del programa y luego se hace una pausa de 1.2 segundos.
  # Salida: Se cierra el programa.
  
  limpiar_pantalla()
  print("\n-------------------------------------\n|     Prefiere la Moda Circular     |\n| Gracias por usar nuestro programa |\n-------------------------------------")
  time.sleep(1.2)  # Hace la pausa de 1.2 segundos
  sys.exit()  # Cierra el programa

# Submenú Empresas Adheridas
def sub_1():
  # Proceso: Dependiendo de la entrada ingresada, se ejecuta una función específica que muestra información sobre empresas adheridas a nuestro proyecto o se regresa al menú principal.
  
  limpiar_pantalla()
  empr = input("EcoEnlace Circular\n------------------\n\n----------------------\n- EMPRESAS ADHERIDAS -\n----------------------\n\nAquí podrás encontrar la lista de empresas adheridas a la plataforma. ¡Te invitamos a visitar sus páginas!\n\n(1) Ecocitex\n(2) Renueva tu clóset\n(3) Vestuá\n(4) Nostalgic\n(5) Paris ropa x ropa\n(6) H&M: Let's close the loop\n\n(7) Volver al menú principal\n\nElige una de las opciones: ")
  try:
    if empr == "1":
      def ecocitex():
        # Proceso: Dependiendo de la entrada ingresada, se muestra la publicidad o la página de la empresa ECOCITEX, o se regresa a menús previos del programa.
        
        limpiar_pantalla()
        #EN ESTA PARTE VA LA INFORMACIÓN DE ECOCITEX
        ecocit = input('EcoEnlace Circular\n------------------\n\n------------\n- ECOCITEX -\n------------\n\nEcocitex se encarga de recolectar ropa en desuso para luego vender la que esté en buen estado y reciclar la que no lo esté haciendo "lana".\n\n"Mitigamos 5,8 toneladas de co2 equivalente por cada tonelada de ropa que reciclamos"\n----------------------------------\n\n(1) Ver publicidad\n(2) Visitar página web\n(3) Volver atrás\n(4) Volver al menú principal\n\nElige una de las opciones: ')
        try:
          if ecocit == "1":
            limpiar_pantalla()
            input("EcoEnlace Circular\n------------------\n\nSe abrirá la publicidad de Ecocitex en tu navegador.\n\nPresiona ENTER para continuar.")
            url = "https://drive.google.com/file/d/1cDxX8o0RC0Yqe2Ac1LeAoKXFp-Kb6GfF/view"
            webbrowser.open(url)  # Abre la publicidad en el navegador
            ecocitex()
          elif ecocit == "2":
            limpiar_pantalla()
            url = "https://www.ecocitex.cl/"
            input(f"EcoEnlace Circular\n------------------\n\nSe abrirá página web de Ecocitex en tu navegador:\n{url}\n\nPresiona ENTER para continuar.")
            webbrowser.open(url)  # Abre la página de ECOCITEX en el navegador
            ecocitex()
          elif ecocit == "3":
            sub_1()
          elif ecocit == "4":
            run()
          else:
            ecocitex()
        except ValueError:
          ecocitex()
      ecocitex()
    elif empr == "2":
      def rentucloset():
        # Proceso: Dependiendo de la entrada ingresada, se muestra la publicidad o la página de la empresa RENUEVA TU CLÓSET, o se regresa a menús previos del programa.
        
        limpiar_pantalla()
        #EN ESTA PARTE VA LA INFORMACIÓN DE RENUEVA TU CLÓSET
        rtc = input('EcoEnlace Circular\n------------------\n\n---------------------\n- RENUEVA TU CLÓSET -\n---------------------\n\nRenueva tu clóset es una comunidad online donde mujeres comparten, compran y venden su ropa, contribuyendo a la moda circular.\n\n"Somos un marketplace en donde puedes publicar la ropa usada que tengas en buen estado con la finalidad de conseguir un cliente potencial para ella."\n----------------------------------\n\n(1) Ver publicidad\n(2) Visitar página web\n(3) Volver atrás\n(4) Volver al menú principal\n\nElige una de las opciones: ')
        try:
          if rtc == "1":
            limpiar_pantalla()
            input("EcoEnlace Circular\n------------------\n\nSe abrirá la publicidad de Renueva tu clóset en tu navegador.\n\nPresiona ENTER para continuar.")
            url = "https://drive.google.com/file/d/1M9Pd8qXTdocAP8Lj_LtSwkAEuswfWWo2/view"
            webbrowser.open(url)  # Abre la publicidad de RENUEVA TU CLÓSET en el navegador
            rentucloset()
          elif rtc == "2":
            limpiar_pantalla()
            url = "https://www.renuevatucloset.cl/home"
            input(f"EcoEnlace Circular\n------------------\n\nSe abrirá página web de Renueva tu clóset en tu navegador:\n{url}\n\nPresiona ENTER para continuar.")
            webbrowser.open(url)  # Abre la página web de RENUEVA TU CLÓSET en el navegador
            rentucloset()
          elif rtc == "3":
            sub_1()
          elif rtc == "4":
            run()
          else:
            rentucloset()
        except ValueError:
          rentucloset()
      rentucloset()
    elif empr == "3":
      def vestua():
        # Proceso: Dependiendo de la entrada ingresada, se muestra la publicidad o la página de la empresa VESTUÁ, o se regresa a menús previos del programa.
        
        limpiar_pantalla()
        #EN ESTA PARTE VA LA INFORMACIÓN DE VESTUA
        vest = input('EcoEnlace Circular\n------------------\n\n----------\n- VESTUÁ -\n----------\n\nVestuá se encarga de recolectar, revisar, publicar y revender ropa en desuso, contribuyendo a la moda circular.\n\n"Creamos una plataforma que no solo te permite conseguir las prendas de tus sueños, sino que te sumerge en un mundo de estilo y moda circular que te dejará maravillada."\n----------------------------------\n\n(1) Ver publicidad\n(2) Visitar página web\n(3) Volver atrás\n(4) Volver al menú principal\n\nElige una de las opciones: ')
        try:
          if vest == "1":
            limpiar_pantalla()
            input("EcoEnlace Circular\n------------------\n\nSe abrirá la publicidad de Vestuá en tu navegador.\n\nPresiona ENTER para continuar.")
            url = "https://drive.google.com/file/d/1II60L7DqkQqTrl8Bbz_ugMNUNYKXBNMK/view"
            webbrowser.open(url)  # Abre la publicidad de VESTUÁ en el navegador
            vestua()
          elif vest == "2":
            limpiar_pantalla()
            url = "https://www.vestua.cl/store"
            input(f"EcoEnlace Circular\n------------------\n\nSe abrirá página web de Vestuá en tu navegador:\n{url}\n\nPresiona ENTER para continuar.")
            webbrowser.open(url)  # Abre la página web de VESTUÁ en el navegador
            vestua()
          elif vest == "3":
            sub_1()
          elif vest == "4":
            run()
          else:
            vestua()
        except ValueError:
          vestua()
      vestua()
    elif empr == "4":
      def nostalgic():
        # Proceso: Dependiendo de la entrada ingresada, se muestra la publicidad o la página de la empresa NOSTALGIC, o se regresa a menús previos del programa.
        
        limpiar_pantalla()
        #EN ESTA PARTE VA LA INFORMACIÓN DE NOSTALIC
        nost = input('EcoEnlace Circular\n------------------\n\n-------------\n- NOSTALGIC -\n-------------\n\nSiendo la primera cadena de tiendas de segunda mano en Sudamerica, Nostalgic contribuye de forma directa a la moda circular.\n\n"Pocos saben que detrás de esta gran selección de tesoros también hay una gran filosofía que es La clave del Slow Fashion. RECICLA, REDUCE, REUTILIZA"\n----------------------------------\n\n(1) Ver publicidad\n(2) Visitar página web\n(3) Volver atrás\n(4) Volver al menú principal\n\nElige una de las opciones: ')
        try:
          if nost == "1":
            limpiar_pantalla()
            input("EcoEnlace Circular\n------------------\n\nSe abrirá la publicidad de Nostalgic en tu navegador.\n\nPresiona ENTER para continuar.")
            url = "https://drive.google.com/file/d/1S9dhLUkQ_QMohqxCdVmr4FVQOgG7eWma/view"
            webbrowser.open(url)  # Abre la publicidad de NOSTALGIC en el navegador
            nostalgic()
          elif nost == "2":
            limpiar_pantalla()
            url = "https://nostalgic.cl/"
            input(f"EcoEnlace Circular\n------------------\n\nSe abrirá página web de Nostalgic en tu navegador:\n{url}\n\nPresiona ENTER para continuar.")
            webbrowser.open(url)  # Abre la página web de nostalgic en el navegador
            nostalgic()
          elif nost == "3":
            sub_1()
          elif nost == "4":
            run()
          else:
            nostalgic()
        except ValueError:
          nostalgic()
      nostalgic()
    elif empr == "5":
      def parisrxr():
        # Proceso: Dependiendo de la entrada ingresada, se muestra la publicidad o la página de la empresa PARIS ROPA X ROPA, o se regresa a menús previos del programa.
        
        limpiar_pantalla()
        #EN ESTA PARTE VA LA INFORMACIÓN DE PARIS ROPA X ROPA
        paris = input('EcoEnlace Circular\n------------------\n\n---------------------\n- PARIS ROPA X ROPA -\n---------------------\n\nEs un proyecto de reciclaje textil de Paris, que desde el año 2013 ha reciclado más de 1.000 toneladas de ropa, evitando que ésta llegue a vertederos y aportando a la moda circular.\n\n"Trae a Paris la ropa que ya no puedas reutilizar y nosotros nos encargaremos de reciclarla junto a Retex y Ecofiber empresas chilenas de reciclaje textil."\n----------------------------------\n\n(1) Ver publicidad\n(2) Visitar página web\n(3) Volver atrás\n(4) Volver al menú principal\n\nElige una de las opciones: ')
        try:
          if paris == "1":
            limpiar_pantalla()
            input("EcoEnlace Circular\n------------------\n\nSe abrirá la publicidad de Paris ropa x ropa en tu navegador.\n\nPresiona ENTER para continuar.")
            url = "https://drive.google.com/file/d/17Hs_sJ3TkxQAjNzKpNe0xZMm3OBRg0wP/view"
            webbrowser.open(url)  # Abre la publicidad de PARI ROPA X ROPA en el navegador
            parisrxr()
          elif paris == "2":
            limpiar_pantalla()
            url = "https://www.paris.cl/sostenibilidad/iniciativas/ropa-por-ropa/"
            input(f"EcoEnlace Circular\n------------------\n\nSe abrirá página web de Paris ropa x ropa en tu navegador:\n{url}\n\nPresiona ENTER para continuar.")
            webbrowser.open(url)  # Abre la página web de PARIS ROPA X ROPA en el navegador
            parisrxr()
          elif paris == "3":
            sub_1()
          elif paris == "4":
            run()
          else:
            parisrxr()
        except ValueError:
          parisrxr()
      parisrxr()
    elif empr == "6":
      def hym():
        # Proceso: Dependiendo de la entrada ingresada, se muestra la publicidad o la página de la empresa H&M, o se regresa a menús previos del programa.
        
        limpiar_pantalla()
        #EN ESTA PARTE VA LA INFORMACIÓN DE H&M
        hm = input('EcoEnlace Circular\n------------------\n\n-----------------------------\n- H&M: LET´S CLOSE THE LOOP -\n-----------------------------\n\nEs un programa de H&M que se encarga de la recogida de ropa en desuso, con cajas de reciclaje en sus tiendas de todo el mundo.\n\n"Entrega la bolsa con las prendas usadas en caja. Y si eres miembro de H&M, recibirás un cupón digital de agradecimiento que podrás utilizar en tu próxima compra. ¡Fácil!"\n----------------------------------\n\n(1) Ver publicidad\n(2) Visitar página web\n(3) Volver atrás\n(4) Volver al menú principal\n\nElige una de las opciones: ')
        try:
          if hm == "1":
            limpiar_pantalla()
            input("EcoEnlace Circular\n------------------\n\nSe abrirá la publicidad de H&M: Let's close the loop en tu navegador.\n\nPresiona ENTER para continuar.")
            url = "https://drive.google.com/file/d/1cviZWUeGemgsYwXP9zT_Bd2c1hUQ-ILV/view"
            webbrowser.open(url)  # Abre la publicidad de H&M en el navegador
            hym()
          elif hm == "2":
            limpiar_pantalla()
            url = "https://www2.hm.com/es_es/sostenibilidad-en-hm/our-work/close-the-loop.html"
            input(f"EcoEnlace Circular\n------------------\n\nSe abrirá página web de H&M: Let's close the loop en tu navegador:\n{url}\n\nPresiona ENTER para continuar.")
            webbrowser.open(url)  # Abre la página web de H&M en el navegador
            hym()
          elif hm == "3":
            sub_1()
          elif hm == "4":
            run()
          else:
            hym()
        except ValueError:
          hym()
      hym()
    elif empr == "7":
      run()
    else:
      sub_1()
  except ValueError:
    sub_1()

# Submenú Quiénes somos
def sub_2():
  # Proceso: Se muestra la información sobre nuestro proyecto por pantalla y se espera la interacción del usuario para regresar al menpu principal.
  
  limpiar_pantalla()
  input("EcoEnlace Circular\n------------------\n\n-------------------\n- ¿QUIÉNES SOMOS? -\n-------------------\n\nCon la creciente importancia de la moda circular y la necesidad de promover prácticas sostenibles en la industria de la moda, proponemos la implementación de una interfaz para brindar servicios de publicidad a empresas que estén comprometidas con la moda circular de una forma accesible, sencilla y efectiva.\n\nPresiona ENTER para continuar.")
  run()

# Submenú Formulario
def sub_3():
  # Proceso: Se introduce el formulario de ingreso y se consulta al usuario si desea realizarlo. Si es así, se ejeutan las funciones que contienen las preguntas del formulario. Caso contrario, se puede regresar al menú principal.
  
  limpiar_pantalla()
  form = input("EcoEnlace Circular\n------------------\n\n-----------------------------------\n- FASE DE INSCRIPCIÓN: FORMULARIO -\n-----------------------------------\n\nEn este formulario podrás aplicar para que tu empresa sea ingresada en nuestra plataforma. Luego de que lo hagas, tus respuestas serán revisadas y, de ser necesario, nos contactaremos contigo para solicitarte información adicional.\nEl formulario consiste en preguntas simples que no te tomarán más de 2 minutos.\n\n¿Quieres hacer el formulario?\n\n(1) Sí\n(2) No, volver al menú principal\n\nElige una de las opciones: ")
  try:
    if form == "1":
      def correoyfinal():
        # Proceso: Simula el ingreso de un correo electrónico de contacto al finalizar el formulario. La función es llamada desde pregunta10() tras responder la pregunta 10/10.
        
        limpiar_pantalla()
        correo = input("EcoEnlace Circular\n------------------\n\n------------------------\n- FORMULARIO TERMINADO -\n------------------------\n\n¡Muchas gracias por completar el formulario!\nTus respuestas serán revisadas y, en caso de ser necesario, nos contactaremos contigo.\n\nIngresa tu correo de contacto: ")
        try:
          if not "@" in correo or not "." in correo:  # Se agrega esto para simular que se debe ingresar un correo electrónico válido
            correoyfinal()
          else:
            limpiar_pantalla()
            print("\n----------------\n¡MUCHAS GRACIAS!\n----------------")
            time.sleep(1.2)  # Se esperan 1.2 segundos para regresar
            run()
        except ValueError:
          correoyfinal()
      def pregunta10():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 10. La función es llamada desde pregunta9() tras responder la pregunta 9/10.
        
        limpiar_pantalla()
        p10 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 10/10 -\n-----------------\n\n¿Cómo se integran las preocupaciones y prácticas sostenibles en la toma de decisiones de la empresa?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p10 == "1" or p10 == "2":  # Si se cumple, se avanza al ingreso de correo y final del formulario
            correoyfinal()
          else:
            pregunta10()
        except ValueError:
          pregunta10()
      def pregunta9():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 9. La función es llamada desde pregunta8() tras responder la pregunta 8/10.
        
        limpiar_pantalla()
        p9 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 9/10 -\n-----------------\n\n¿La empresa invierte en investigación y desarrollo de tecnologías o prácticas más sostenibles?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p9 == "1" or p9 == "2":  # Si se cumple, se avanza a la pregunta 10
            pregunta10()
          else:
            pregunta9()
        except ValueError:
          pregunta9()
      def pregunta8():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 8. La función es llamada desde pregunta7() tras responder la pregunta 7/10.
        
        limpiar_pantalla()
        p8 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 8/10 -\n-----------------\n\n¿La empresa informa regularmente sobre su desempeño en sostenibilidad? ¿Publica informes o datos sobre sus impactos ambientales y sociales?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p8 == "1" or p8 == "2":  # Si se cumple, se avanza a la pregunta 9
            pregunta9()
          else:
            pregunta8()
        except ValueError:
          pregunta8()
      def pregunta7():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 7. La función es llamada desde pregunta6() tras responder la pregunta 6/10.
        
        limpiar_pantalla()
        p7 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 7/10 -\n-----------------\n\n¿La empresa apoya proyectos comunitarios o programas sociales? ¿Tiene políticas internas que promueven la diversidad, la equidad y la inclusión?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p7 == "1" or p7 == "2":  # Si se cumple, se avanza a la pregunta 8
            pregunta8()
          else:
            pregunta7()
        except ValueError:
          pregunta7()
      def pregunta6():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 6. La función es llamada desde pregunta5() tras responder la pregunta 5/10.
        
        limpiar_pantalla()
        p6 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 6/10 -\n-----------------\n\n¿Cómo gestiona la empresa sus recursos naturales, como el agua, la energía o los materiales? ¿Hay iniciativas para reducir el uso de recursos no renovables?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p6 == "1" or p6 == "2":  # Si se cumple, se avanza a la pregunta 7
            pregunta7()
          else:
            pregunta6()
        except ValueError:
          pregunta6()
      def pregunta5():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 5. La función es llamada desde pregunta4() tras responder la pregunta 4/10.
        
        limpiar_pantalla()
        p5 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 5/10 -\n-----------------\n\n¿La empresa trabaja con proveedores que también tienen prácticas sostenibles? ¿Realiza auditorías o verifica las condiciones laborales y ambientales de sus proveedores?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p5 == "1" or p5 == "2":  # Si se cumple, se avanza a la pregunta 6
            pregunta6()
          else:
            pregunta5()
        except ValueError:
          pregunta5()
      def pregunta4():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 4. La función es llamada desde pregunta3() tras responder la pregunta 3/10.
        
        limpiar_pantalla()
        p4 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 4/10 -\n-----------------\n\n¿La empresa tiene medidas para reducir sus emisiones de carbono? ¿Ha establecido objetivos de reducción de la huella de carbono?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p4 == "1" or p4 == "2":  # Si se cumple, se avanza a la pregunta 5
            pregunta5()
          else:
            pregunta4()
        except ValueError:
          pregunta4()
      def pregunta3():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 3. La función es llamada desde pregunta2() tras responder la pregunta 2/10.
        
        limpiar_pantalla()
        p3 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 3/10 -\n-----------------\n\n¿La empresa tiene políticas públicas o compromisos escritos relacionados con la sostenibilidad ambiental, social o de gobernanza corporativa?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p3 == "1" or p3 == "2":  # Si se cumple, se avanza a la pregunta 4
            pregunta4()
          else:
            pregunta3()
        except ValueError:
          pregunta3()
      def pregunta2():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 2. La función es llamada desde pregunta1() tras responder la pregunta 1/10.
        
        limpiar_pantalla()
        p2 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 2/10 -\n-----------------\n\n¿Las etiquetas y empaques de los productos que ofreces son biodegradables?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p2 == "1" or p2 == "2":  # Si se cumple, se avanza a la pregunta 3
            pregunta3()
          else:
            pregunta2()
        except ValueError:
          pregunta2()
      def pregunta1():
        # Proceso: Simula el ingreso de una respuesta a la pregunta 1. La función es llamada desde el menú anterior tras el usuario seleccionar que quiere responder el formulario (opción 1).
        
        limpiar_pantalla()
        p1 = input("EcoEnlace Circular\n------------------\n\n-----------------\n- PREGUNTA 1/10 -\n-----------------\n\nDurante el último año, ¿tu organización/proyecto/empresa ha estado trabajando de manera sostenible?\n\n(1) Sí\n(2) No\n\nElige una de las opciones: ")
        try:
          if p1 == "1" or p1 == "2":  # Si se cumple, se avanza a la pregunta 2
            pregunta2()
          else:
            pregunta1()
        except ValueError:
          pregunta1()
      pregunta1()
    elif form == "2":
      run()
    else:
      sub_3()
  except ValueError:
    sub_3()

# Submenú Extras
def sub_4():
  # Proceso: Cuando sea agregado, se mostrará el menú de extras y sus diferentes opciones. De momento muestra el mensaje de que aún no hay extras y espera la interacción del usuario para continuar (regresar al menú principal).
  
  limpiar_pantalla()
  input("\nAún no agregamos extras. Vuelve más tarde :)\n\nPresiona ENTER para continuar.")
  run()

# Menú principal
def run():
  # Proceso: Se muestra el menú principal y se pide la entrada del usuario para ir accediendo a los distintos submenús de la herramienta. Dependiendo de la opción (1,2,3,4,5) ingresada, es la función que se ejecutará luego y que corresponde a un submenú.
  
  limpiar_pantalla()
  menu = input("EcoEnlace Circular\n------------------\n\nBrindamos publicidad a empresas que estén comprometidas con la moda circular.\n\n(1) Empresas adheridas\n(2) ¿Quiénes somos?\n(3) Fase de Inscripción\n(4) Extras\n(5) Salir\n\nElige una de las opciones: ")
  try:
    if menu == "1":  # Verifica la igualdad y ejecuta el submenú de EMPRESAS ADHERIDAS
      sub_1()
    elif menu == "2":  # Verifica la igualdad y ejecuta el submenpu de QUIENES SOMOS
      sub_2()
    elif menu == "3":  # Verifica la igualdad y ejecuta el submenú de FASE DE INSCRIPCIÓN
      sub_3()
    elif menu == "4":  # Verifica la igualdad y ejecuta el submenú de EXTRAS
      sub_4()
    elif menu == "5":  # Verifica la igualdad y ejecuta el submenú de SALIDA
      salida()
    else:
      run()
  except ValueError:
    run()
run() # PUNTO DE INICIO DEL PROGRAMA AL EJECUTARSE