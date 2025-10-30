export default function Integrations() {
  const integrations = [
    {
      name: 'Gmail',
      icon: '📧',
      description: 'Send and receive emails',
      status: 'connected',
      lastSync: '2 mins ago',
    },
    {
      name: 'Google Sheets',
      icon: '📊',
      description: 'Read and write spreadsheet data',
      status: 'connected',
      lastSync: '10 mins ago',
    },
    {
      name: 'Slack',
      icon: '💬',
      description: 'Team communication',
      status: 'disconnected',
      lastSync: null,
    },
    {
      name: 'Google Drive',
      icon: '📁',
      description: 'Manage files and folders',
      status: 'connected',
      lastSync: '1 hour ago',
    },
    {
      name: 'Microsoft Teams',
      icon: '👥',
      description: 'Team collaboration',
      status: 'disconnected',
      lastSync: null,
    },
    {
      name: 'Outlook',
      icon: '📬',
      description: 'Email and calendar',
      status: 'disconnected',
      lastSync: null,
    },
  ]

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Integrations</h1>
        <p className="mt-1 text-sm text-gray-600">
          Connect your tools to automate workflows
        </p>
      </div>

      {/* Integrations Grid */}
      <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
        {integrations.map((integration) => (
          <div
            key={integration.name}
            className="bg-white shadow rounded-lg p-6 hover:shadow-lg transition-shadow"
          >
            <div className="flex items-start justify-between">
              <div className="flex items-center space-x-3">
                <span className="text-3xl">{integration.icon}</span>
                <div>
                  <h3 className="text-lg font-semibold text-gray-900">{integration.name}</h3>
                  <p className="text-sm text-gray-600">{integration.description}</p>
                </div>
              </div>
            </div>
            
            <div className="mt-4 pt-4 border-t">
              <div className="flex items-center justify-between">
                <div>
                  <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                    integration.status === 'connected'
                      ? 'bg-green-100 text-green-800'
                      : 'bg-gray-100 text-gray-800'
                  }`}>
                    {integration.status === 'connected' ? '● Connected' : '○ Not connected'}
                  </span>
                  {integration.lastSync && (
                    <p className="text-xs text-gray-500 mt-1">
                      Last sync: {integration.lastSync}
                    </p>
                  )}
                </div>
                {integration.status === 'connected' ? (
                  <button className="text-sm text-red-600 hover:text-red-700">
                    Disconnect
                  </button>
                ) : (
                  <button className="px-4 py-2 text-sm bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors">
                    Connect
                  </button>
                )}
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* IBM watsonx Section */}
      <div className="bg-gradient-to-r from-blue-600 to-blue-800 rounded-lg p-6 text-white">
        <div className="flex items-center space-x-4">
          <div className="text-4xl">🤖</div>
          <div className="flex-1">
            <h3 className="text-lg font-semibold">IBM watsonx Orchestrate</h3>
            <p className="text-sm text-blue-100 mt-1">
              Core AI orchestration platform powering NileFlow
            </p>
          </div>
          <span className="px-3 py-1 bg-green-500 text-white rounded-full text-xs font-medium">
            ● Active
          </span>
        </div>
      </div>
    </div>
  )
}
