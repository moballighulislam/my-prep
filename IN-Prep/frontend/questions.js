// what is debounce?
function debounce(fn,delay){
    let timer
    return function(...args){
        clearTimeout(timer)

        timer = setTimeout(()=>{
            fn(...args)
        },delay)
    }
}

function searchUser(query){
    console.log("API call for:",query)
}

const debounceSearch = debounce(searchUser, 500)

const input = document.getElementById("search")

input.addEventListener("keyup",function(e){
    debounceSearch(e.target.value)
})