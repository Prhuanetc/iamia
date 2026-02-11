import { useAuth } from "@/_core/hooks/useAuth";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { MessageCircle, Database, Zap, Settings, ArrowRight } from "lucide-react";
import { useLocation } from "wouter";

export default function Home() {
  const { user, isAuthenticated } = useAuth();
  const [, setLocation] = useLocation();

  const features = [
    {
      icon: MessageCircle,
      title: "Chat com IA",
      description: "Converse com seu assistente pessoal que se lembra de tudo",
      path: "/chat",
      color: "from-blue-500 to-cyan-500"
    },
    {
      icon: Database,
      title: "Gerenciar Memória",
      description: "Gerencie sua memória persistente e comandos",
      path: "/memory",
      color: "from-purple-500 to-pink-500"
    },
    {
      icon: Zap,
      title: "Automação",
      description: "Execute tarefas automáticas em sites com login Google",
      path: "/automation",
      color: "from-cyan-500 to-blue-500"
    }
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900">
      {/* Navigation */}
      <nav className="bg-gray-800/50 backdrop-blur border-b border-gray-700 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
          <div className="flex items-center gap-2">
            <div className="text-2xl">🤖</div>
            <h1 className="text-xl font-bold text-white">MIA - Assistente de IA Pessoal</h1>
          </div>
          <div className="flex items-center gap-4">
            {isAuthenticated && user && (
              <span className="text-gray-300 text-sm">{user.name}</span>
            )}
            <Button variant="outline" className="text-gray-300 border-gray-600 hover:bg-gray-700">
              <Settings className="w-4 h-4 mr-2" />
              Configurações
            </Button>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 py-20">
        <div className="text-center space-y-6 mb-20">
          <h2 className="text-5xl md:text-6xl font-bold text-white">
            <span className="bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">MIA</span> - Seu Assistente de IA Pessoal
          </h2>
          <p className="text-xl text-gray-300 max-w-2xl mx-auto">
            Um assistente inteligente com memória persistente, capacidade de análise de imagens, 
            busca na web e automação de navegador com login Google.
          </p>
          <div className="flex gap-4 justify-center">
            <Button
              onClick={() => setLocation("/chat")}
              className="bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 text-white px-8 py-6 text-lg"
            >
              Começar a Conversar
              <ArrowRight className="w-5 h-5 ml-2" />
            </Button>
          </div>
        </div>

        {/* Features Grid */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-20">
          {features.map((feature) => {
            const Icon = feature.icon;
            return (
              <Card
                key={feature.path}
                className="bg-gray-800 border-gray-700 hover:border-gray-600 transition cursor-pointer group overflow-hidden"
                onClick={() => setLocation(feature.path)}
              >
                <div className={`h-1 bg-gradient-to-r ${feature.color}`} />
                <div className="p-6 space-y-4">
                  <div className={`w-12 h-12 rounded-lg bg-gradient-to-br ${feature.color} flex items-center justify-center group-hover:scale-110 transition`}>
                    <Icon className="w-6 h-6 text-white" />
                  </div>
                  <div>
                    <h3 className="text-lg font-bold text-white">{feature.title}</h3>
                    <p className="text-gray-400 text-sm mt-2">{feature.description}</p>
                  </div>
                  <div className="flex items-center text-blue-400 group-hover:translate-x-2 transition">
                    <span className="text-sm font-semibold">Acessar</span>
                    <ArrowRight className="w-4 h-4 ml-2" />
                  </div>
                </div>
              </Card>
            );
          })}
        </div>

        {/* Features Section */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-12 mb-20">
          <div className="space-y-6">
            <h3 className="text-3xl font-bold text-white">Funcionalidades Principais</h3>
            <div className="space-y-4">
              {[
                "💾 Memória Persistente com ChromaDB",
                "🧠 Integração com Google Gemini API",
                "🖼️ Análise avançada de imagens",
                "🔍 Busca na internet em tempo real",
                "🤖 Automação de navegador com Playwright",
                "🔐 Login automático com Google",
                "💾 Comandos persistentes personalizados",
                "⚡ Interface web moderna e responsiva"
              ].map((feature, idx) => (
                <div key={idx} className="flex items-center gap-3 text-gray-300">
                  <div className="w-2 h-2 bg-blue-400 rounded-full" />
                  <span>{feature}</span>
                </div>
              ))}
            </div>
          </div>

          <div className="bg-gradient-to-br from-gray-800 to-gray-900 rounded-lg p-8 border border-gray-700">
            <h4 className="text-xl font-bold text-white mb-4">Como Funciona</h4>
            <div className="space-y-4">
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-blue-600 flex items-center justify-center text-white font-bold">1</div>
                <div>
                  <p className="font-semibold text-white">Converse</p>
                  <p className="text-gray-400 text-sm">Envie mensagens e imagens para análise</p>
                </div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-purple-600 flex items-center justify-center text-white font-bold">2</div>
                <div>
                  <p className="font-semibold text-white">Memória Aprende</p>
                  <p className="text-gray-400 text-sm">Tudo é armazenado e recuperado automaticamente</p>
                </div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-cyan-600 flex items-center justify-center text-white font-bold">3</div>
                <div>
                  <p className="font-semibold text-white">Automatize</p>
                  <p className="text-gray-400 text-sm">Execute tarefas em sites automaticamente</p>
                </div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-pink-600 flex items-center justify-center text-white font-bold">4</div>
                <div>
                  <p className="font-semibold text-white">Gerencia</p>
                  <p className="text-gray-400 text-sm">Controle sua memória e comandos persistentes</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* CTA Section */}
        <div className="bg-gradient-to-r from-blue-600/20 to-purple-600/20 border border-blue-500/30 rounded-lg p-12 text-center">
          <h3 className="text-2xl font-bold text-white mb-4">Pronto para começar?</h3>
          <p className="text-gray-300 mb-6">Acesse o chat para começar a conversar com seu assistente pessoal</p>
          <Button
            onClick={() => setLocation("/chat")}
            className="bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 text-white px-8 py-3"
          >
            Ir para o Chat
            <ArrowRight className="w-4 h-4 ml-2" />
          </Button>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 border-t border-gray-800 mt-20">
        <div className="max-w-7xl mx-auto px-4 py-8 text-center text-gray-400 text-sm">
          <p>MIA - Assistente de IA Pessoal © 2026 - Desenvolvido com ❤️</p>
        </div>
      </footer>
    </div>
  );
}
