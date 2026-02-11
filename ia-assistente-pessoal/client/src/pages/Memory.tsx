import React, { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card } from '@/components/ui/card';
import { Loader2, Search, Trash2, Plus, RefreshCw } from 'lucide-react';

interface MemoryItem {
  id: string;
  document: string;
  metadata: Record<string, any>;
  distance: number;
}

interface Command {
  id: string;
  command: string;
  description: string;
  active: boolean;
  timestamp: string;
}

export default function Memory() {
  const [searchQuery, setSearchQuery] = useState('');
  const [searchResults, setSearchResults] = useState<MemoryItem[]>([]);
  const [activeCommands, setActiveCommands] = useState<Command[]>([]);
  const [loading, setLoading] = useState(false);
  const [stats, setStats] = useState<any>(null);
  const [newCommand, setNewCommand] = useState({ command: '', description: '' });
  const [selectedCollection, setSelectedCollection] = useState('conversations');

  useEffect(() => {
    loadStats();
    loadActiveCommands();
  }, []);

  const loadStats = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/memory/stats');
      const data = await response.json();
      setStats(data);
    } catch (error) {
      console.error('Erro ao carregar estatísticas:', error);
    }
  };

  const loadActiveCommands = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/commands');
      const data = await response.json();
      setActiveCommands(data.commands);
    } catch (error) {
      console.error('Erro ao carregar comandos:', error);
    }
  };

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!searchQuery.trim()) return;

    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/memory/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          query: searchQuery,
          collection: selectedCollection,
          n_results: 10,
        }),
      });

      const data = await response.json();
      setSearchResults(data.results);
    } catch (error) {
      console.error('Erro ao buscar:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleAddCommand = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newCommand.command.trim() || !newCommand.description.trim()) return;

    try {
      const response = await fetch('http://localhost:8000/api/commands', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          command: newCommand.command,
          description: newCommand.description,
          active: true,
        }),
      });

      if (response.ok) {
        setNewCommand({ command: '', description: '' });
        loadActiveCommands();
      }
    } catch (error) {
      console.error('Erro ao adicionar comando:', error);
    }
  };

  const handleDeleteItem = async (itemId: string) => {
    if (!confirm('Deseja deletar este item?')) return;

    try {
      await fetch(`http://localhost:8000/api/memory/${itemId}?collection=${selectedCollection}`, {
        method: 'DELETE',
      });
      setSearchResults(prev => prev.filter(item => item.id !== itemId));
    } catch (error) {
      console.error('Erro ao deletar:', error);
    }
  };

  const handleToggleCommand = async (commandId: string, active: boolean) => {
    try {
      await fetch(`http://localhost:8000/api/commands/${commandId}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ active: !active }),
      });
      loadActiveCommands();
    } catch (error) {
      console.error('Erro ao atualizar comando:', error);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 p-4">
      <div className="max-w-6xl mx-auto space-y-6">
        {/* Header */}
        <div className="bg-gradient-to-r from-purple-600 to-pink-600 text-white p-6 rounded-lg shadow-lg">
          <h1 className="text-3xl font-bold">MIA - Gerenciador de Memória</h1>
          <p className="text-purple-100">Gerencie sua memória persistente e comandos</p>
        </div>

        {/* Stats */}
        {stats && (
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <Card className="bg-gray-800 border-gray-700 p-4">
              <div className="text-gray-400 text-sm">Conversas</div>
              <div className="text-3xl font-bold text-white">{stats.total_conversations}</div>
            </Card>
            <Card className="bg-gray-800 border-gray-700 p-4">
              <div className="text-gray-400 text-sm">Comandos</div>
              <div className="text-3xl font-bold text-white">{stats.total_commands}</div>
            </Card>
            <Card className="bg-gray-800 border-gray-700 p-4">
              <div className="text-gray-400 text-sm">Contexto</div>
              <div className="text-3xl font-bold text-white">{stats.total_context}</div>
            </Card>
            <Card className="bg-gray-800 border-gray-700 p-4">
              <div className="text-gray-400 text-sm">Total</div>
              <div className="text-3xl font-bold text-white">{stats.total_items}</div>
            </Card>
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Busca na Memória */}
          <div className="lg:col-span-2 space-y-4">
            <Card className="bg-gray-800 border-gray-700 p-6">
              <h2 className="text-xl font-bold text-white mb-4">Buscar na Memória</h2>
              
              <form onSubmit={handleSearch} className="space-y-4">
                <div className="flex gap-2">
                  <select
                    value={selectedCollection}
                    onChange={(e) => setSelectedCollection(e.target.value)}
                    className="bg-gray-700 border border-gray-600 text-white rounded px-3 py-2"
                  >
                    <option value="conversations">Conversas</option>
                    <option value="commands">Comandos</option>
                    <option value="context">Contexto</option>
                  </select>
                  
                  <Input
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    placeholder="Digite para buscar..."
                    className="flex-1 bg-gray-700 border-gray-600 text-white"
                  />
                  
                  <Button
                    type="submit"
                    disabled={loading}
                    className="bg-purple-600 hover:bg-purple-700"
                  >
                    {loading ? (
                      <Loader2 className="w-4 h-4 animate-spin" />
                    ) : (
                      <Search className="w-4 h-4" />
                    )}
                  </Button>
                </div>
              </form>

              {/* Resultados */}
              <div className="mt-6 space-y-3 max-h-96 overflow-y-auto">
                {searchResults.length === 0 ? (
                  <p className="text-gray-400 text-center py-8">Nenhum resultado encontrado</p>
                ) : (
                  searchResults.map(item => (
                    <div
                      key={item.id}
                      className="bg-gray-700 p-4 rounded border border-gray-600 hover:border-purple-500 transition"
                    >
                      <div className="flex justify-between items-start gap-4">
                        <div className="flex-1">
                          <p className="text-white text-sm">{item.document.substring(0, 200)}...</p>
                          <p className="text-gray-400 text-xs mt-2">
                            {item.metadata.timestamp && new Date(item.metadata.timestamp).toLocaleString('pt-BR')}
                          </p>
                        </div>
                        <Button
                          variant="destructive"
                          size="sm"
                          onClick={() => handleDeleteItem(item.id)}
                        >
                          <Trash2 className="w-4 h-4" />
                        </Button>
                      </div>
                    </div>
                  ))
                )}
              </div>
            </Card>
          </div>

          {/* Comandos Persistentes */}
          <div className="space-y-4">
            <Card className="bg-gray-800 border-gray-700 p-6">
              <h2 className="text-xl font-bold text-white mb-4">Comandos Persistentes</h2>

              {/* Novo Comando */}
              <form onSubmit={handleAddCommand} className="space-y-3 mb-6 pb-6 border-b border-gray-700">
                <Input
                  value={newCommand.command}
                  onChange={(e) => setNewCommand({ ...newCommand, command: e.target.value })}
                  placeholder="Nome do comando"
                  className="bg-gray-700 border-gray-600 text-white text-sm"
                />
                <textarea
                  value={newCommand.description}
                  onChange={(e) => setNewCommand({ ...newCommand, description: e.target.value })}
                  placeholder="Descrição"
                  className="w-full bg-gray-700 border border-gray-600 text-white rounded px-3 py-2 text-sm"
                  rows={3}
                />
                <Button
                  type="submit"
                  className="w-full bg-purple-600 hover:bg-purple-700"
                >
                  <Plus className="w-4 h-4 mr-2" />
                  Adicionar
                </Button>
              </form>

              {/* Lista de Comandos */}
              <div className="space-y-2 max-h-96 overflow-y-auto">
                {activeCommands.length === 0 ? (
                  <p className="text-gray-400 text-center py-4">Nenhum comando ativo</p>
                ) : (
                  activeCommands.map(cmd => (
                    <div
                      key={cmd.id}
                      className="bg-gray-700 p-3 rounded border border-gray-600 hover:border-purple-500 transition"
                    >
                      <div className="flex items-start justify-between gap-2">
                        <div className="flex-1">
                          <p className="text-white font-semibold text-sm">{cmd.command}</p>
                          <p className="text-gray-300 text-xs">{cmd.description}</p>
                        </div>
                        <button
                          onClick={() => handleToggleCommand(cmd.id, cmd.active)}
                          className={`px-2 py-1 rounded text-xs font-semibold ${
                            cmd.active
                              ? 'bg-green-600 text-white'
                              : 'bg-gray-600 text-gray-300'
                          }`}
                        >
                          {cmd.active ? '✓' : '✕'}
                        </button>
                      </div>
                    </div>
                  ))
                )}
              </div>
            </Card>
          </div>
        </div>
      </div>
    </div>
  );
}
