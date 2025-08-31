// Em src/App.jsx
import { useState, useEffect } from 'react';
import './App.css';

function App() {
  // Estado para guardar a lista de turmas que vem da API
  const [turmas, setTurmas] = useState([]);
  // Estado para guardar os dados do formulário
  const [nomeTurma, setNomeTurma] = useState('');
  const [nomeProfessor, setNomeProfessor] = useState('');


  // useEffect para buscar os dados da API quando o componente carregar
  useEffect(() => {
    // A função fetch faz a requisição para a sua API Python
    fetch('http://localhost:8000/turmas/')
      .then(response => response.json())
      .then(data => setTurmas(data)) // Atualiza o estado com os dados recebidos
      .catch(error => console.error('Erro ao buscar turmas:', error));
  }, []); // O array vazio [] garante que isso rode apenas uma vez

  // Função para lidar com o envio do formulário
  const handleSubmit = (event) => {
    event.preventDefault(); // Impede o recarregamento da página

    const novaTurma = {
      nome: nomeTurma,
      professor: nomeProfessor,
    };

    fetch('http://localhost:8000/turmas/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(novaTurma),
    })
    .then(response => response.json())
    .then(data => {
        console.log(data.mensagem);
        // Limpa o formulário e recarrega a lista
        setNomeTurma('');
        setNomeProfessor('');
        // Simplesmente recarregamos a página para ver a nova turma.
        // Uma abordagem mais avançada atualizaria o estado 'turmas'.
        window.location.reload();
    })
    .catch(error => console.error('Erro ao criar turma:', error));
  };


  return (
    <div className="App">
      <header className="App-header">
        <h1>Sistema de Gestão de Turmas</h1>

        {/* Formulário para criar nova turma */}
        <form onSubmit={handleSubmit}>
          <input
            type="text"
            placeholder="Nome da Turma"
            value={nomeTurma}
            onChange={(e) => setNomeTurma(e.target.value)}
            required
          />
          <input
            type="text"
            placeholder="Professor"
            value={nomeProfessor}
            onChange={(e) => setNomeProfessor(e.target.value)}
          />
          <button type="submit">Criar Turma</button>
        </form>

        {/* Lista de Turmas */}
        <h2>Turmas existentes</h2>
        <ul>
          {turmas.map(turma => (
            <li key={turma.id}>
              <strong>{turma.nome}</strong> (Professor: {turma.professor || 'Não definido'})
            </li>
          ))}
        </ul>
      </header>
    </div>
  );
}

export default App;