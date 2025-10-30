export default function Dashboard() {
  const stats = [
    { name: 'Time Saved', value: '156.5 hrs', change: '+12.3%', trend: 'up' },
    { name: 'Active Workflows', value: '12', change: '+2', trend: 'up' },
    { name: 'Tasks Completed', value: '798', change: '+48', trend: 'up' },
    { name: 'Success Rate', value: '94.2%', change: '+1.5%', trend: 'up' },
  ]

  const recentTasks = [
    { id: 1, name: 'Generate Weekly Report', status: 'completed', time: '2 mins ago' },
    { id: 2, name: 'Process Leave Approval', status: 'in_progress', time: '5 mins ago' },
    { id: 3, name: 'Send Meeting Reminder', status: 'completed', time: '15 mins ago' },
  ]

  return (
    <div className="space-y-6">
      {/* Stats Grid */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat) => (
          <div key={stat.name} className="bg-white overflow-hidden shadow rounded-lg">
            <div className="p-5">
              <div className="flex items-center">
                <div className="flex-1">
                  <dt className="text-sm font-medium text-gray-500 truncate">{stat.name}</dt>
                  <dd className="mt-1 text-3xl font-semibold text-gray-900">{stat.value}</dd>
                </div>
              </div>
              <div className="mt-4">
                <span className={`text-sm font-medium ${
                  stat.trend === 'up' ? 'text-green-600' : 'text-red-600'
                }`}>
                  {stat.change}
                </span>
                <span className="text-sm text-gray-500"> from last week</span>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Quick Actions */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-lg font-medium text-gray-900 mb-4">Quick Actions</h2>
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
          <button className="p-4 border-2 border-dashed border-gray-300 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-colors">
            <div className="text-center">
              <span className="text-2xl">📧</span>
              <p className="mt-2 text-sm font-medium text-gray-900">Send Email</p>
            </div>
          </button>
          <button className="p-4 border-2 border-dashed border-gray-300 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-colors">
            <div className="text-center">
              <span className="text-2xl">📊</span>
              <p className="mt-2 text-sm font-medium text-gray-900">Generate Report</p>
            </div>
          </button>
          <button className="p-4 border-2 border-dashed border-gray-300 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition-colors">
            <div className="text-center">
              <span className="text-2xl">✅</span>
              <p className="mt-2 text-sm font-medium text-gray-900">New Approval</p>
            </div>
          </button>
        </div>
      </div>

      {/* Recent Tasks */}
      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-lg font-medium text-gray-900 mb-4">Recent Tasks</h2>
        <div className="space-y-4">
          {recentTasks.map((task) => (
            <div key={task.id} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
              <div className="flex items-center space-x-3">
                <div className={`w-2 h-2 rounded-full ${
                  task.status === 'completed' ? 'bg-green-500' : 'bg-yellow-500'
                }`} />
                <span className="text-sm font-medium text-gray-900">{task.name}</span>
              </div>
              <span className="text-xs text-gray-500">{task.time}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
