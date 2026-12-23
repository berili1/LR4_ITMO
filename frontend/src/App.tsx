import {FormEvent,useState} from 'react'
type Resource={id:number;name:string;classification:string;allowed:boolean}
type User={login:string;clearance:string}
export default function App(){
 const [login,setLogin]=useState(''),[password,setPassword]=useState('')
 const [user,setUser]=useState<User|null>(null),[resources,setResources]=useState<Resource[]>([])
 const [message,setMessage]=useState(''),[kind,setKind]=useState(''),[opened,setOpened]=useState('')
 async function register(e:FormEvent){
  e.preventDefault();setMessage('Выполняется регистрация…');setKind('');setOpened('')
  try{
   const r=await fetch('/api/register',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({login,password})})
   const d=await r.json();if(!r.ok)throw Error(d.detail||'Ошибка регистрации')
   setMessage(`${d.message}. Уровень допуска: ${d.user.clearance}.`);setKind('success');setPassword('');await load(d.user.login)
  }catch(x){setMessage(x instanceof Error?x.message:'Ошибка соединения');setKind('error')}
 }
 async function load(name=login){
  try{const r=await fetch(`/api/resources?login=${encodeURIComponent(name)}`);const d=await r.json();if(!r.ok)throw Error(d.detail||'Ошибка')
   setUser(d.user);setResources(d.resources);setOpened('')
  }catch(x){setUser(null);setResources([]);setMessage(x instanceof Error?x.message:'Ошибка');setKind('error')}
 }
 async function open(item:Resource){
  try{const r=await fetch(`/api/resources/${item.id}?login=${encodeURIComponent(user!.login)}`);const d=await r.json();if(!r.ok)throw Error(d.detail||'Доступ запрещён');setOpened(`${d.name}: ${d.content}`)}
  catch(x){setOpened(x instanceof Error?x.message:'Доступ запрещён')}
 }
 return <main className="shell">
  <header className="hero"><div className="eyebrow">ЛАБОРАТОРНАЯ РАБОТА № 4 · ВАРИАНТ 1</div><h1>Мандатная модель доступа</h1><p>Регистрация пользователя и проверка уровня допуска к защищённым ресурсам.</p></header>
  <section className="panel"><div className="heading"><span>01</span><div><h2>Регистрация</h2><p>Создайте пользователя в PostgreSQL</p></div></div>
   <form onSubmit={register}><label>Логин<input value={login} onChange={e=>setLogin(e.target.value)} minLength={3} maxLength={32} pattern="[A-Za-z0-9._-]{3,32}" placeholder="student_01" required/></label>
   <label>Пароль<input type="password" value={password} onChange={e=>setPassword(e.target.value)} minLength={8} placeholder="Заглавная, строчная, цифра, спецсимвол" required/></label><button>Зарегистрироваться</button></form>
   {message&&<div className={`notice ${kind}`}>{message}</div>}
  </section>
  <section className="panel"><div className="heading"><span>02</span><div><h2>Защищённые ресурсы</h2><p>Решение о доступе принимает backend</p></div></div>
   <div className="lookup"><label>Логин пользователя<input value={login} onChange={e=>setLogin(e.target.value)} placeholder="Введите логин"/></label><button type="button" className="secondary" onClick={()=>load()}>Проверить доступ</button></div>
   {user&&<div className="user">Пользователь: <b>{user.login}</b><span>Уровень допуска: <b>{user.clearance}</b></span></div>}
   {resources.map(item=><article className="resource" key={item.id}><div><b>{item.name}</b><small>{item.classification}</small></div><div className="actions"><strong className={item.allowed?'yes':'no'}>{item.allowed?'Доступ разрешён':'Недостаточный допуск'}</strong><button disabled={!item.allowed} type="button" onClick={()=>open(item)}>Открыть</button></div></article>)}
   {opened&&<div className="notice result">{opened}</div>}
   {!user&&<p className="hint">После регистрации нажмите «Проверить доступ», чтобы увидеть ресурсы.</p>}
  </section>
  <section className="levels">{[['public','Общедоступный'],['internal','Внутренний'],['confidential','Конфиденциальный'],['secret','Секретный']].map(([a,b])=><div key={a}><b>{a}</b><small>{b}</small></div>)}</section>
  <footer>Орлов К. П. · Мухтаров А. К.</footer>
 </main>
}
