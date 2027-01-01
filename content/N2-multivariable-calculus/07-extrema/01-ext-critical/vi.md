---
title: Nơi tấm ván nằm ngang
form: 2
quote: "Đánh rơi giữa nhà gỗ và đỉnh núi: một hòn bi. Bi bao giờ cũng biết đường đi, và đường nào cũng là đường xuống."
by: "Giấy báo dán ở cửa nhà gỗ"
---

Tấm biển được chở lên vào một ngày thứ Ba, buộc chung với một bánh pho mát. Biển bằng gỗ sồi, khắc chữ ĐỈNH NÚI, chữ nào cũng to bằng bàn tay, để đem dựng ở chỗ cao nhất trên núi. Con la thồ biển đến căn Nhà Gỗ Tròn thì hạ xuống sân rồi quay về, vì tiền công chỉ tính đến đó.

Bác giữ nhà gỗ đọc tấm biển hai lượt. Bác là người cẩn thận, tối nào cũng đếm thìa, và chiếc thìa cong nào bác cũng nhớ ai đã làm cong. Nhưng về đỉnh núi thì bác chỉ biết một điều: đỉnh núi ở ngoài kia. Khách hỏi đường, bác mở cửa và chúc họ may mắn.

Thế là cô bé Alice và cậu bạn Oliver nhận việc đi dựng biển. Hai bạn được giao một cái búa, hai cái đinh và tấm bản đồ vẫn treo ở lối vào. Bác mở cửa, chúc hai bạn may mắn. Ngoài cửa là sương mù, trắng như cái đĩa và cũng kiệm lời như cái đĩa.

## Hai mươi lăm con số

Trên bản đồ, mỗi nơi có hai con số: $x$ là số kilômét về phía đông của nhà gỗ, $y$ là số kilômét về phía bắc. Phía tây và phía nam thì mang dấu trừ. Tờ giấy chỉ vẽ từ $-2$ đến $2$. Ở góc bản đồ có ghi công thức tính độ cao theo mét:

$$h(x,y)=1200+100\bigl(p(x)+p(y)\bigr),\qquad p(t)=3t-t^3.$$

Chỉ cần biết vài giá trị của $p$ là đủ dùng.

| $t$ | −2 | −1 | 0 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| $p(t)$ | 2 | −2 | 0 | 2 | −2 |

Nhà gỗ ở $(0;\ 0)$, cao $1200$ mét. Ở $(1;\ 1)$, độ cao là $1200+100(2+2)=1600$. Cứ thế Alice điền số vào mọi nơi có tọa độ nguyên.

![Hình 1. Độ cao của 25 nơi, tính bằng mét. Nhà gỗ ở chính giữa. Bạn hãy tìm số lớn nhất.](figs/01-vi.svg)

Số lớn nhất là $1600$, và số ấy có mặt bốn lần, trong đó ba lần ở mép giấy. Đáng ngại hơn, ngọn núi đâu chỉ gồm 25 nơi. Ở khoảng giữa hai con số có thể có một đỉnh mà bảng bỏ sót, và chẳng ai ghi nổi độ cao của mọi chỗ. Cần có một quy tắc cho biết nên tìm ở những nơi nào.

Alice ngồi xuống bậc cửa để nghĩ quy tắc ấy. Oliver thì nghĩ xong rồi. Cậu ôm tấm biển, cầm theo một cái thớt và một hòn bi. "Đã lên đến đỉnh thì đất không lên nữa," cậu nói. "Thớt đặt xuống sẽ nằm ngang, hòn bi sẽ nằm yên. Tớ cứ đi cho đến lúc ấy." Rồi sương mù khép lại sau lưng cậu như tấm rèm.

## Vì sao tấm ván phải nằm ngang

Quy tắc của Oliver đúng. Trong sách, đó là **định lý Fermat**, gọi theo tên Pierre de Fermat, một quan tòa ở Toulouse, người đã đi tìm các giá trị lớn nhất và nhỏ nhất từ những năm 1630. Vì sao quy tắc ấy đúng thì cũng dễ thấy. Tấm ván đặt xuống đất tại một điểm chính là hình ảnh ở Chương 4: ván chạm đất ở điểm ấy, và theo hướng nào thì cũng dốc đúng như mặt đất, nên trong những bước ngắn có thể coi ván là đất. Giả sử điểm ấy là đỉnh, nghĩa là quanh đó không có chỗ nào cao hơn.

![Hình 2. Ba tấm ván nhìn từ phía nam, hướng đông ở bên phải. Ở hình nào thì chấm xanh có thể là đỉnh?](figs/02-vi.svg)

Nếu ván dốc lên về phía đông thì chỉ cần bước một bước ngắn về đông là tới chỗ cao hơn, vậy điểm ấy không phải là đỉnh. Nếu ván dốc xuống về phía đông, tức là dốc lên về phía tây, thì bước một bước ngắn về tây cũng tới chỗ cao hơn. Độ dốc về phía đông chỉ còn có thể bằng $0$. Về phía bắc cũng vậy. Mà tấm ván đã nằm ngang theo hướng đông và theo hướng bắc thì nằm ngang theo mọi hướng: đi trên ván $a$ về đông rồi $b$ về bắc thì lên cao thêm $a\cdot0+b\cdot0=0$.

Ở chỗ thấp nhất của một vùng trũng, lý lẽ vẫn thế, chỉ cần đổi "cao" thành "thấp". Ở đó tấm ván cũng phải nằm ngang.

## Hai độ dốc, hai phương trình

Vậy Alice đi tìm những nơi mà cả hai độ dốc đều bằng $0$. Trước hết cô thử một bước ở ngay nhà gỗ. Đi về đông $100$ mét thì $x=0{,}1$ và $p(0{,}1)=0{,}3-0{,}001=0{,}299$, nên độ cao là $1229{,}9$ mét. Đi một phần mười kilômét mà lên $29{,}9$ mét, vậy độ dốc vào khoảng $300$ mét trên mỗi kilômét.

Tính cho đúng thì như sau. Độ dốc của $3t$ là $3$, của $t^3$ là $3t^2$, vậy độ dốc của $p$ là $3-3t^2$. Đi về đông thì chỉ $x$ thay đổi, đi về bắc thì chỉ $y$ thay đổi. Ta được hai đạo hàm riêng, tức là độ dốc về phía đông và độ dốc về phía bắc tại điểm $(x;\ y)$:

$$\frac{\partial h}{\partial x}=300(1-x^2),\qquad\frac{\partial h}{\partial y}=300(1-y^2).$$

Tại nhà gỗ, cả hai đều là $300$: nhà gỗ nằm trên sườn dốc, không phải trên đỉnh. Độ dốc thứ nhất bằng $0$ khi $x=1$ hoặc $x=-1$. Độ dốc thứ hai bằng $0$ khi $y=1$ hoặc $y=-1$. Cả hai phải bằng $0$ ở cùng một nơi. Có hai cách chọn $x$, hai cách chọn $y$, tất cả là bốn nơi.

![Hình 3. Trên các đường màu cam, độ dốc về đông bằng 0. Trên các đường đứt màu xanh, độ dốc về bắc bằng 0. Chỉ bốn giao điểm là nằm trên cả hai loại đường.](figs/03-vi.svg)

Một độ dốc bằng $0$ thì chưa đủ. Tại $(1;\ 0)$, về phía đông đất không dốc, nhưng về phía bắc đất vẫn lên $300$ mét trên mỗi kilômét. Đặt hòn bi của Oliver ở đó, bi sẽ lăn về phía nam.

Nơi mà mọi đạo hàm riêng đều bằng $0$ gọi là **điểm dừng**. Gradient, mũi tên ghép từ hai độ dốc, ở đó là $(0;\ 0)$: nó không có độ dài và không chỉ hướng nào. Vậy nếu có một đỉnh nằm phía trong bản đồ thì đỉnh ấy phải là một trong bốn điểm dừng này.

::: {.verse}
**Bốn nơi**

| Phía đông phẳng, phía bắc yên,
| Bốn nơi ván nghỉ nằm trên bản đồ.
| Trong sương, tấm biển đang chờ:
| Nơi nào là đỉnh, bây giờ hỏi ai?
:::

## Điều hòn bi không nói

Việc tiếp theo là nhìn quanh. Alice tính độ cao tại bốn nơi, rồi độ cao cách đó $100$ mét, thẳng về đông, tây, bắc và nam. Chẳng hạn từ $(1;\ 1)$ đi về đông thì $p(1{,}1)=3{,}3-1{,}331=1{,}969$, và độ cao là $1200+100(1{,}969+2)=1596{,}9$.

| Nơi | Tại đó | Đông | Tây | Bắc | Nam |
|---|---:|---:|---:|---:|---:|
| $(1;\ 1)$ | 1600 | 1596,9 | 1597,1 | 1596,9 | 1597,1 |
| $(-1;\ -1)$ | 800 | 802,9 | 803,1 | 802,9 | 803,1 |
| $(1;\ -1)$ | 1200 | 1196,9 | 1197,1 | 1202,9 | 1203,1 |
| $(-1;\ 1)$ | 1200 | 1202,9 | 1203,1 | 1196,9 | 1197,1 |

Dòng đầu trông giống một cái đỉnh, dòng thứ hai giống đáy một chỗ trũng. Ở dòng thứ ba, đất xuống về phía đông và phía tây nhưng lên về phía bắc và phía nam. Nơi như thế là một cái **đèo**. Đường qua dãy núi thường chọn chỗ ấy: hai bên đường đất lên cao, còn phía trước và phía sau đất thấp dần.

![Hình 4. Bốn nơi ván nằm ngang, trên bản đồ và trong không gian. Màu cam là cao, màu xanh là thấp. Hãy xem các đường mức chạy thế nào quanh 1600 và 800, và chạy thế nào ở gần 1200.](figs/04-vi.svg)

Gần trưa, sương tan, và từ bậc cửa người ta nhìn thấy Oliver. Cậu đã đi cho đến khi hòn bi nằm yên, rồi dựng tấm biển ngay tại đó, đóng cả hai cái đinh. Cậu còn thấy đường lên đỉnh sao mà nhẹ chân. Cậu đang đứng ở $(-1;\ -1)$, dưới đáy chỗ trũng, cao $800$ mét, và một con bò đang chăm chú đọc hai chữ ĐỈNH NÚI.

::: {.verse}
**Lời hòn bi**

| Bi lăn thì chớ dừng chân,
| Ngược đường bi chạy, leo dần lên trên.
| Bi nằm, chớ vội đặt tên:
| Là đèo, là trũng, hay miền đỉnh cao?
| Hỏi bi, bi đáp thì thào:
| "Ván nằm ngang đấy, tớ nào biết hơn."
:::

Vậy định lý Fermat chỉ đọc được theo một chiều. Ở đỉnh thì ván nằm ngang, nhưng ván nằm ngang chưa chắc đã là đỉnh.

Bây giờ có thể gọi tên theo sách. Một hàm số có **cực đại địa phương** tại một điểm nếu trong một vùng nhỏ quanh điểm ấy không nơi nào có giá trị lớn hơn, và có **cực tiểu địa phương** nếu không nơi nào có giá trị nhỏ hơn. Nếu mọi nơi khác ở gần đều thật sự nhỏ hơn, hoặc thật sự lớn hơn, ta thêm chữ *chặt*. Chữ "địa phương" nghĩa là chỉ so với hàng xóm: gò đất chuột chũi đùn lên cũng là một cực đại địa phương. Gọi chung cả hai là **cực trị địa phương**. Đèo thì không phải cực đại, cũng không phải cực tiểu.

Nhưng xem bốn người hàng xóm đã đủ để dựng biển chưa? Người hỏi là giáo sư Abel, nãy giờ vẫn ngồi sau cánh cửa trông bánh pho mát. Nói chung là chưa, vì chỗ cao hơn có thể nằm ở một hướng chưa ai thử. Riêng với bản đồ này thì chứng minh được $(1;\ 1)$ là đỉnh. Độ dốc của $p$ là $3-3t^2$, dương ở khoảng giữa $-1$ và $1$, âm ở bên ngoài. Vậy khi $t$ đi từ $-2$ đến $2$, giá trị $p$ xuống từ $2$ đến $-2$, lên tới $2$ tại $t=1$, rồi lại xuống. Không bao giờ $p$ vượt quá $2$. Vì thế trên bản đồ không nơi nào cao hơn $1200+100(2+2)=1600$, và quanh $(1;\ 1)$ mọi nơi khác đều thấp hơn. Oliver nhổ hai cái đinh, vác biển leo lên $800$ mét, và dựng nó vào đúng chỗ.

## Chóp lều và mép giấy

Trên đường về, hai bạn đi qua hai nơi mà quy tắc tấm ván không nói được gì.

Nơi thứ nhất là một cái lều đáy tròn có cột cao $3$ mét. Tại mỗi chỗ, mái lều cao bằng $3$ mét trừ đi khoảng cách đến cột. Từ chóp lều, cứ đi về đông một mét thì xuống một mét, mà đi về tây cũng xuống đúng như thế. Không tấm ván nào dốc xuống cả hai phía cùng một lúc. Vậy ở chóp không có ván, không có độ dốc, không có phương trình nào. Thế mà chóp lại là nơi cao nhất của cái lều.

![Hình 5. Bên trái: trên chóp lều, tấm ván nào cũng bập bênh. Bên phải: đi dọc đường x = 1 từ mép dưới của bản đồ. Ở mép giấy, độ cao là 1600 và tấm ván rất dốc.](figs/05-vi.svg)

Nơi thứ hai là $(1;\ -2)$, ở mép dưới của bản đồ. Ở đó đất cao $1200+100(2+2)=1600$ mét, bằng đỉnh núi, mà độ dốc về phía bắc là $300(1-4)=-900$. Tấm ván dốc như mái nhà. Lý lẽ của ta cần một bước về bắc và một bước về nam. Ở mép giấy, bước về nam rơi ra ngoài bản đồ, và lý lẽ cũng rơi theo.

Vậy muốn tìm nơi cao nhất thì phải xem ba loại: những điểm có ván nằm ngang, những điểm không đặt được ván, và mép. Chỉ loại thứ nhất mới có phương trình. Chuyện cái mép sẽ được kể riêng trong truyện thứ năm của chương này.

## Con đường đã đi

![Hình 6. Việc tìm đỉnh rút lại thành một danh sách ngắn. Các ô bên dưới là những nơi mà hai phương trình không tìm ra.](figs/06-vi.svg)

Trên ngọn núi này, xem hướng đông và hướng bắc là xong, vì độ cao là tổng của một phần chỉ biết $x$ và một phần chỉ biết $y$. Buổi tối, bác giữ nhà gỗ múc canh vào một cái bát bác tự tay đẽo. Từ giữa bát đi thẳng về đông, tây, nam hoặc bắc, lòng bát đều lên cao dần. Oliver đã thử cả bốn hướng. Vậy chỗ canh đang chảy vào chiếc dép của bác là từ đâu ra?

## Bí mật toán học

> **Cực trị địa phương:** $f$ có cực đại địa phương tại $\mathbf a$ nếu $f(\mathbf x)\le f(\mathbf a)$ với mọi $\mathbf x$ trong một hình cầu nào đó quanh $\mathbf a$. Với cực tiểu địa phương thì thay bằng $\ge$. Cực trị là chặt nếu dấu bằng chỉ xảy ra tại $\mathbf x=\mathbf a$.
>
> **Điểm dừng:** điểm $\mathbf a$ có $\nabla f(\mathbf a)=\mathbf 0$, nghĩa là mọi đạo hàm riêng tại đó đều bằng $0$.
>
> **Định lý Fermat:** nếu $f$ có cực trị địa phương tại $\mathbf a$, nếu $f$ xác định trong cả một hình cầu quanh $\mathbf a$, và nếu mọi đạo hàm riêng tại $\mathbf a$ đều tồn tại, thì $\mathbf a$ là điểm dừng.
>
> **Chiều ngược lại không đúng:** điểm dừng có thể là cực đại, cực tiểu, hoặc không là gì trong hai thứ ấy.

Chữ đậm $\mathbf a$ chỉ một điểm, ở đây có hai tọa độ, còn $\nabla f(\mathbf a)$ là gradient tại điểm ấy. Hình cầu quanh $\mathbf a$ gồm mọi điểm cách $\mathbf a$ gần hơn một khoảng cho trước; trên bản đồ thì đó là một hình tròn. Khi có nhiều ẩn hơn, lý lẽ vẫn thế: mỗi lần chỉ thay đổi một tọa độ, và lần nào độ dốc cũng phải bằng $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý Fermat | Hòn bi nằm yên trên đỉnh | Loại bỏ gần hết mọi nơi |
| Điểm dừng | Bốn giao điểm của bốn đường | Biến việc đi tìm thành phương trình |
| Cực đại, cực tiểu, đèo | Ba dòng của bảng | Biết ván nằm ngang có thể nghĩa là gì |
| Địa phương | Gò đất của chuột chũi | Chỉ so với hàng xóm |
| Không có ván | Chóp lều | Nhớ rằng phương trình có thể bỏ sót đỉnh |
| Mép | Cao 1600 mét mà ván rất dốc | Phải xem riêng cái mép |

## Thử nghĩ xem

1. Tìm điểm dừng của $f(x,y)=x^2+xy+y^2-3y$. Hai độ dốc là $2x+y$ và $x+2y-3$. Tại đó $f$ bằng bao nhiêu?
2. Mặt đất $x^2-y^2$ có một điểm dừng. Đó là đỉnh, chỗ trũng hay đèo?
3. Một mặt bàn phẳng thì nơi nào cũng cao như nhau. Không kể mép bàn, những điểm nào là điểm dừng? Những điểm nào là cực đại địa phương? Những điểm nào là cực đại chặt?

::: {.answers}
**Lời giải.** 1. Từ $2x+y=0$ suy ra $y=-2x$, rồi $x-4x-3=0$ cho $x=-1$ và $y=2$. Giá trị là $1-2+4-6=-3$. 2. Hai độ dốc là $2x$ và $-2y$, nên điểm dừng là $(0;\ 0)$. Về phía đông đất lên, về phía bắc đất xuống: đó là đèo. 3. Mọi điểm đều là điểm dừng. Mọi điểm đều là cực đại địa phương, và cũng là cực tiểu địa phương, vì không hàng xóm nào cao hơn hay thấp hơn. Không điểm nào là cực đại chặt.
:::

## Ghi chú lịch sử

**Lá thư về đồi và thung lũng.** Tháng 10 năm 1870, nhà vật lý James Clerk Maxwell gửi cho một tạp chí bài viết về đỉnh, đáy và đèo, kèm một lá thư. Ông thú nhận rằng phần lớn nội dung đã được Arthur Cayley nghĩ ra trước, trong một bài về đường mức in năm 1859. Nhưng vì "những ý niệm lơ mơ về chuyện này quá phổ biến" nên ông vẫn gửi. Trong bài, ông cho một mặt nước tưởng tượng dâng lên từ đáy biển sâu nhất và theo dõi những vùng đất còn nhô lên. Mỗi lần một vùng bị cắt làm hai, chỗ cắt là một cái đèo. Với những điểm thấp nhất, ông mượn của Cayley một từ tiếng Anh ngộ nghĩnh: Immit.

*Nguồn: J. Clerk Maxwell, "On Hills and Dales", Philosophical Magazine, tháng 12 năm 1870, in lại trong The Scientific Papers of James Clerk Maxwell, tập 2, trang 233 đến 240.*
