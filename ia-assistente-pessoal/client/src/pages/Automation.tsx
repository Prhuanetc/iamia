import React, { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card } from '@/components/ui/card';
import { Loader2, Play, RotateCcw, Eye, Zap } from 'lucide-react';

interface AutomationLog {
  timestamp: string;
  action: string;
  status: string;
  details: Record<string, any>;
}

export default function Automation() {
  const [url, setUrl] = useState('');
  const [selector, setSelector] = useState('');
  const [action, setAction] = useState('navigate');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [history, setHistory] = useState<AutomationLog[]>([]);
  const [browserStatus, setBrowserStatus] = useState('not_initialized');
  const [formData, setFormData] = useState('');

  useEffect(() => {
    loadBrowserStatus();
    loadHistory();
  }, []);

  const loadBrowserStatus = async () => {
    try {
      const response = await fetch('http://localhost:8000/health');
      const data = await response.json();
      setBrowserStatus(data.browser_status);
    } catch (error) {
      console.error('Erro ao carregar status:', error);
    }
  };

  const loadHistory = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/browser/history');
      const data = await response.json();
      setHistory(data.history);
    } catch (error) {
      console.error('Erro ao carregar histórico:', error);
    }
  };

  const handleInitializeBrowser = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/browser/initialize', {
        method: 'POST',
      });
      const data = await response.json();
      if (data.success) {
        setBrowserStatus('initialized');
        alert('Navegador inicializado com sucesso!');
      }
    } catch (error) {
      console.error('Erro:', error);
      alert('Erro ao inicializar navegador');
    } finally {
      setLoading(false);
    }
  };

  const handleLoginGoogle = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://localhost:8000/api/browser/login-google', {
        method: 'POST',
      });
      const data = await response.json();
      if (data.success) {
        alert('Login Google realizado com sucesso!');
      } else {
        alert('Erro ao fazer login: ' + data.message);
      }
    } catch (error) {
      console.error('Erro:', error);
      alert('Erro ao fazer login');
    } finally {
      setLoading(false);
      loadHistory();
    }
  };

  const handleExecuteAction = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);

    try {
      const payload: any = { action };

      if (action === 'navigate' && url) {
        payload.url = url;
      } else if (action === 'fill_form' && formData) {
        payload.form_data = JSON.parse(formData);
      } else if (['click', 'extract_text', 'wait'].includes(action) && selector) {
        payload.selector = selector;
      } else if (action === 'execute_js' && selector) {
        payload.script = selector;
      }

      const response = await fetch('http://localhost:8000/api/browser/automate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });

      const data = await response.json();
      setResult(data);
      loadHistory();
    } catch (error) {
      console.error('Erro:', error);
      alert('Erro ao executar ação');
    } finally {
      setLoading(false);
    }
  };

  const handleCloseBrowser = async () => {
    if (!confirm('Deseja fechar o navegador?')) return;

    setLoading(true);
    try {
      await fetch('http://localhost:8000/api/browser/close', {
        method: 'POST',
      });
      setBrowserStatus('not_initialized');
      alert('Navegador fechado');
    } catch (error) {
      console.error('Erro:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 p-4">
      <div className="max-w-6xl mx-auto space-y-6">
        {/* Header */}
        <div className="bg-gradient-to-r from-cyan-600 to-blue-600 text-white p-6 rounded-lg shadow-lg">
          <h1 className="text-3xl font-bold">MIA - Automação de Navegador</h1>
          <p className="text-cyan-100">Execute tarefas automáticas em sites</p>
        </div>

        {/* Status e Controles */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <Card className="bg-gray-800 border-gray-700 p-4">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-gray-400 text-sm">Status do Navegador</p>
                <p className="text-white font-semibold capitalize">{browserStatus}</p>
              </div>
              <div
                className={`w-4 h-4 rounded-full ${
                  browserStatus === 'initialized' ? 'bg-green-500' : 'bg-red-500'
                }`}
              />
            </div>
          </Card>

          <Button
            onClick={handleInitializeBrowser}
            disabled={loading || browserStatus === 'initialized'}
            className="bg-green-600 hover:bg-green-700 h-auto"
          >
            {loading ? (
              <Loader2 className="w-4 h-4 animate-spin mr-2" />
            ) : (
              <Play className="w-4 h-4 mr-2" />
            )}
            Inicializar Navegador
          </Button>

          <Button
            onClick={handleLoginGoogle}
            disabled={loading || browserStatus !== 'initialized'}
            className="bg-blue-600 hover:bg-blue-700 h-auto"
          >
            {loading ? (
              <Loader2 className="w-4 h-4 animate-spin mr-2" />
            ) : (
              <Zap className="w-4 h-4 mr-2" />
            )}
            Login Google
          </Button>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Painel de Controle */}
          <div className="lg:col-span-2">
            <Card className="bg-gray-800 border-gray-700 p-6">
              <h2 className="text-xl font-bold text-white mb-4">Executar Ação</h2>

              <form onSubmit={handleExecuteAction} className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-300 mb-2">
                    Tipo de Ação
                  </label>
                  <select
                    value={action}
                    onChange={(e) => setAction(e.target.value)}
                    className="w-full bg-gray-700 border border-gray-600 text-white rounded px-3 py-2"
                  >
                    <option value="navigate">Navegar para URL</option>
                    <option value="click">Clicar em Elemento</option>
                    <option value="extract_text">Extrair Texto</option>
                    <option value="extract_all">Extrair Todos os Textos</option>
                    <option value="fill_form">Preencher Formulário</option>
                    <option value="screenshot">Capturar Screenshot</option>
                    <option value="wait">Aguardar Elemento</option>
                    <option value="execute_js">Executar JavaScript</option>
                  </select>
                </div>

                {['navigate'].includes(action) && (
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-2">
                      URL
                    </label>
                    <Input
                      value={url}
                      onChange={(e) => setUrl(e.target.value)}
                      placeholder="https://example.com"
                      className="bg-gray-700 border-gray-600 text-white"
                    />
                  </div>
                )}

                {['click', 'extract_text', 'wait'].includes(action) && (
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-2">
                      Seletor CSS
                    </label>
                    <Input
                      value={selector}
                      onChange={(e) => setSelector(e.target.value)}
                      placeholder=".class-name ou #id-name"
                      className="bg-gray-700 border-gray-600 text-white"
                    />
                  </div>
                )}

                {action === 'execute_js' && (
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-2">
                      Código JavaScript
                    </label>
                    <textarea
                      value={selector}
                      onChange={(e) => setSelector(e.target.value)}
                      placeholder="document.querySelector(...)"
                      className="w-full bg-gray-700 border border-gray-600 text-white rounded px-3 py-2"
                      rows={4}
                    />
                  </div>
                )}

                {action === 'fill_form' && (
                  <div>
                    <label className="block text-sm font-medium text-gray-300 mb-2">
                      Dados do Formulário (JSON)
                    </label>
                    <textarea
                      value={formData}
                      onChange={(e) => setFormData(e.target.value)}
                      placeholder='{"selector1": "value1", "selector2": "value2"}'
                      className="w-full bg-gray-700 border border-gray-600 text-white rounded px-3 py-2"
                      rows={4}
                    />
                  </div>
                )}

                <Button
                  type="submit"
                  disabled={loading || browserStatus !== 'initialized'}
                  className="w-full bg-cyan-600 hover:bg-cyan-700"
                >
                  {loading ? (
                    <>
                      <Loader2 className="w-4 h-4 animate-spin mr-2" />
                      Executando...
                    </>
                  ) : (
                    <>
                      <Play className="w-4 h-4 mr-2" />
                      Executar
                    </>
                  )}
                </Button>
              </form>

              {/* Resultado */}
              {result && (
                <div className="mt-6 p-4 bg-gray-700 rounded border border-gray-600">
                  <p className="text-sm text-gray-300 mb-2">
                    <span className={result.success ? 'text-green-400' : 'text-red-400'}>
                      {result.success ? '✓ Sucesso' : '✗ Erro'}
                    </span>
                  </p>
                  {result.result && (
                    <pre className="text-xs text-gray-200 overflow-auto max-h-40">
                      {JSON.stringify(result.result, null, 2)}
                    </pre>
                  )}
                  {result.error && (
                    <p className="text-xs text-red-400">{result.error}</p>
                  )}
                </div>
              )}
            </Card>
          </div>

          {/* Histórico */}
          <div>
            <Card className="bg-gray-800 border-gray-700 p-6">
              <div className="flex justify-between items-center mb-4">
                <h2 className="text-xl font-bold text-white">Histórico</h2>
                <Button
                  variant="outline"
                  size="sm"
                  onClick={loadHistory}
                  className="text-gray-400 border-gray-600 hover:bg-gray-700"
                >
                  <RotateCcw className="w-4 h-4" />
                </Button>
              </div>

              <div className="space-y-2 max-h-96 overflow-y-auto">
                {history.length === 0 ? (
                  <p className="text-gray-400 text-center py-4">Nenhuma ação registrada</p>
                ) : (
                  history.slice().reverse().map((log, idx) => (
                    <div
                      key={idx}
                      className={`p-3 rounded text-xs border ${
                        log.status === 'success'
                          ? 'bg-green-900/30 border-green-700 text-green-300'
                          : 'bg-red-900/30 border-red-700 text-red-300'
                      }`}
                    >
                      <p className="font-semibold">{log.action}</p>
                      <p className="text-gray-400">
                        {new Date(log.timestamp).toLocaleTimeString('pt-BR')}
                      </p>
                    </div>
                  ))
                )}
              </div>

              <Button
                onClick={handleCloseBrowser}
                disabled={loading || browserStatus !== 'initialized'}
                variant="destructive"
                className="w-full mt-4"
              >
                Fechar Navegador
              </Button>
            </Card>
          </div>
        </div>
      </div>
    </div>
  );
}
