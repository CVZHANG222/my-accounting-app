const API_URL = " https://xxxxxxxxx"; // 如果真机调试，请换成电脑局域网IP

Page({
  data: {
    bills: [],
    amount: '',
    category: '',
    note: '',
    keyword: '',
    currentEditingId: null
  },

  onLoad() {
    this.loadBills();
  },

  // 加载列表
  loadBills() {
    wx.request({
      url: `${API_URL}/bills`,
      data: { q: this.data.keyword },
      method: 'GET',
      success: (res) => {
        this.setData({ bills: res.data });
      }
    });
  },

  // 提交数据（新增/修改）
  submitData() {
    const { amount, category, note, currentEditingId } = this.data;
    if (!amount || !category) {
      wx.showToast({ title: '金额和分类必填', icon: 'none' });
      return;
    }

    const isEdit = !!currentEditingId;
    const url = isEdit ? `${API_URL}/update-bill/${currentEditingId}` : `${API_URL}/add-bill`;
    const method = isEdit ? 'PUT' : 'POST';

    wx.request({
      url: url,
      method: method,
      data: { amount: parseFloat(amount), category, note },
      success: (res) => {
        if (res.statusCode === 200) {
          wx.showToast({ title: isEdit ? '修改成功' : '添加成功' });
          this.resetForm();
          this.loadBills();
        }
      }
    });
  },

  // 删除
  deleteBill(e) {
    const id = e.currentTarget.dataset.id;
    wx.showModal({
      title: '确认',
      content: '确定要删除这条记录吗？',
      success: (res) => {
        if (res.confirm) {
          wx.request({
            url: `${API_URL}/delete-bill/${id}`,
            method: 'DELETE',
            success: () => {
              this.loadBills();
            }
          });
        }
      }
    });
  },

  // 进入编辑状态
  startEdit(e) {
    const item = e.currentTarget.dataset.item;
    this.setData({
      amount: item.amount,
      category: item.category,
      note: item.note,
      currentEditingId: item.id
    });
  },

  // 重置表单
  resetForm() {
    this.setData({
      amount: '',
      category: '',
      note: '',
      currentEditingId: null
    });
  }
});
