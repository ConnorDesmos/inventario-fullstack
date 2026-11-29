const URL_API = "http://127.0.0.1:8000/productos";

// Función 1: Pedir datos al Backend y dibujarlos en pantalla
async function cargarProductos(){
    // 1. Hacemos la petición GET
    const respuesta = await fetch(URL_API);
    // 2. Traducimos la respuesta de texto JSON a objetos de JavaScript
    const productos = await respuesta.json();

    // 3. Limpiamos la lista visual en HTML
    const listaHTML = document.getElementById("lista-productos");
    listaHTML.innerHTML = "";

    // 4. Recorremos cada producto y creamos un elemento <li> en pantalla
    productos.forEach(prod => {
        const item = document.createElement("li");
        item.textContent = `${prod.nombre} - $${prod.precio}`;

        // aquí voy a crear el boton de eliminar
        const botonEliminar =document.createElement("button");
        botonEliminar.textContent = "Eliminar";

        // lo que hace el boton
        botonEliminar.onclick = async () => {
            await fetch(`${URL_API}/${prod.id}`,{
                method: "DELETE"
            });
            cargarProductos();
        };

        item.appendChild(botonEliminar);
        listaHTML.appendChild(item);
    });
}

// Función 2: Capturar el formulario y enviarlo al Backend
const formulario = document.getElementById("formulario-producto");

formulario.addEventListener("submit", async (evento) => {
    // Evitamos que la página se recargue sola (comportamiento por defecto de HTML)
    evento.preventDefault();

    // Leemos lo que el usuario escribió en las cajitas
    const nombreInput = document.getElementById("nombre").value;
    const precioInput = parseFloat(document.getElementById("precio").value);

    // Enviamos los datos usando POST en formato JSON
    await fetch(URL_API, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            nombre: nombreInput,
            precio: precioInput
        })
    });

    //Limpiamos el formulario y volvemos a pedir la lista actualizada
    formulario.reset();
    cargarProductos();
});
    
//Apenas abra la página, ejecutamos esto para ver lo que ya existía
cargarProductos();