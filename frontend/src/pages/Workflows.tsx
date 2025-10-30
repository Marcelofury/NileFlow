export default function Workflows() {
  const workflows = [
    {
      id: 1,
      name: 'Weekly Report Generator',
      description: 'Automatically generates and emails weekly reports',
      status: 'active',
      executions: 48,
      lastRun: '2 hours ago',
    },
    {
      id: 2,
      name: 'Leave Approval Flow',
      description: 'Handles employee leave requests and approvals',
      status: 'active',
      executions: 36,
      lastRun: '1 day ago',
    },
    {
      id: 3,
      name: 'Invoice Processing',
      description: 'Processes and tracks invoices',
      status: 'paused',
      executions: 28,
      lastRun: '3 days ago',
    },
  ]

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex justify-between items-center">
        <h1 className="text-2xl font-bold text-gray-900">Workflows</h1>
        <button className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors">
          + New Workflow
        </button>
      </div>

      {/* Workflows List */}
      <div className="grid grid-cols-1 gap-6">
        {workflows.map((workflow) => (
          <div key={workflow.id} className="bg-white shadow rounded-lg p-6 hover:shadow-lg transition-shadow">
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <div className="flex items-center space-x-3">
                  <h3 className="text-lg font-semibold text-gray-900">{workflow.name}</h3>
                  <span className={`px-2 py-1 text-xs font-medium rounded-full ${
                    workflow.status === 'active' 
                      ? 'bg-green-100 text-green-800' 
                      : 'bg-yellow-100 text-yellow-800'
                  }`}>
                    {workflow.status}
                  </span>
                </div>
                <p className="mt-2 text-sm text-gray-600">{workflow.description}</p>
                <div className="mt-4 flex items-center space-x-6 text-sm text-gray-500">
                  <span>📊 {workflow.executions} executions</span>
                  <span>🕐 Last run {workflow.lastRun}</span>
                </div>
              </div>
              <div className="flex space-x-2">
                <button className="px-3 py-1 text-sm text-blue-600 hover:bg-blue-50 rounded-lg transition-colors">
                  Edit
                </button>
                <button className="px-3 py-1 text-sm text-gray-600 hover:bg-gray-100 rounded-lg transition-colors">
                  Run
                </button>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}
