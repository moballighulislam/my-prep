"use client"
import { useState } from "react"

export default function Todo(){
 const [todos, setTodos] = useState([])
 const [input,setInput] = useState("")
 const [editId, setEditId] = useState(null)

 const addTodo = ()=>{
  if(input.trim() === "") return

  if(editId){
    const updated = todos.map((item)=> item.id === editId ? {...item, title:input}:item)
    setTodos(updated)
    setEditId(null)
    setInput("")
    return
  }

  const newTodo = {
    id: Date.now(),
    title: input,
    isCompleted:false
  }

  setTodos([...todos,newTodo])
  setInput("")
 }

 const handleEdit = (todo)=>{
  setInput(todo.title)
  setEditId(todo.id)
 }

 const handleDelete = (id) =>{
  const updatedTodo = todos.filter((item)=> item.id !== id)
  setTodos(updatedTodo)
 }
  return (
    <div>
      <input type="text" value={input} onChange={(e)=>setInput(e.target.value)}
      placeholder="Enter Todo" />
      <button onClick={addTodo}>Add todo</button>
      
      <ul>
        {todos.map((todo)=>(
          <li key={todo.id}>
            <span>
              {todo.title} 
              
            </span>
            <button onClick={()=>handleEdit(todo)}>Edit</button>
            <button className="border rounded-sm" onClick={()=>handleDelete(todo.id)}>delete</button>
          </li>
        ))}
      </ul>
    </div>
  )
}