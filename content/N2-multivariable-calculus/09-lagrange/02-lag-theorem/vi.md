---
title: Giá của một ki-lô-mét
form: 2
quote: "Nhận dời đường, chờ lấy ngay. Xin khách đừng đứng chờ trên đường."
by: "Biển treo trên xe của bác sửa đường"
---

"Thưa bác," Hội những người thích ghế cao viết, "chúng tôi đã ngồi thử cái ghế của bác, và chúng tôi muốn được ngồi cao hơn. Xin bác dời con đường về phía đỉnh núi. Điểm cao nhất của đường lên thêm được mét nào, chúng tôi trả tiền mét ấy." Dưới thư có bốn chữ ký và một vết trà, chảy dồn về một phía.

Bác sửa đường không ham tính giá. Cậu Oliver thì ham. Từ hôm đặt ghế, cậu cứ mang theo một con số mà không biết nó dùng để làm gì.

Hiện giờ con đường theo quy định $x+y=1$. (Quy định chính là cái mà sách vở gọi là ràng buộc. Trong truyện, ta cứ gọi nôm na là quy định.) Nó chạy chéo tấm bản đồ quanh nhà gỗ từ tây bắc xuống đông nam, và cắt trục đông ở chỗ cách nhà gỗ $1$ ki-lô-mét. Chỗ cao nhất của nó là $(\frac12;\frac12)$, cao $1475$ mét, và ở đó mũi tên của độ cao bằng $225$ lần mũi tên $(1;1)$ của con đường. Con số của Oliver là số $225$ ấy. Nếu dời đường đi thì quy định trở thành $x+y=c$, và đường cắt trục đông ở chỗ cách nhà gỗ $c$ ki-lô-mét. Ta sẽ đo quãng dời đường dọc theo trục này. Nếu đo thẳng từ đường cũ sang đường mới thì ngắn hơn, chừng $0{,}71$ ki-lô-mét cho mỗi ki-lô-mét trên trục. Với $c=2$, đường đi qua đúng đỉnh núi $(1;1)$.

Khi $c$ tăng một chút thì chỗ cao nhất lên thêm được bao nhiêu?

## Tờ hóa đơn

"Mỗi ki-lô-mét được hai trăm hai mươi lăm mét," Oliver nói. Cậu viết hóa đơn: dời một ki-lô-mét, lên $225$ mét. Hội trả tiền ngay. Đường được dời tới $c=2$, rồi cả Hội vác thước lên núi đo.

Trên đường $x+y=c$, độ cao chỉ phụ thuộc vào tích $x(c-x)$. Thay $y$ bằng $c-x$ thì được

$$h=1200+100\,\big(3c-c^3+3c\,x(c-x)\big)$$

và tích ấy lớn nhất ở chính giữa, khi $x=\frac c2$. Vậy với mỗi $c$ lớn hơn $0$ và không quá $2$, chỗ cao nhất là $(\frac c2;\frac c2)$, và độ cao ở đó là $1200+200\left(3\cdot\frac c2-\left(\frac c2\right)^3\right)$.

| Số $c$ của con đường | Độ cao của chỗ cao nhất | Lên thêm so với $c=1$ | Tính ra trên mỗi ki-lô-mét của trục |
|---:|---:|---:|---:|
| 1,01 | 1477,242 | 2,242 | 224,2 |
| 1,1 | 1496,725 | 21,725 | 217,25 |
| 1,5 | 1565,625 | 90,625 | 181,25 |
| 2 | 1600 | **125** | 125 |

![Hình 1. Con đường được dời về phía đỉnh. Chỗ cao nhất đi theo đường đứt nét.](figs/01-vi.svg)

Dời trọn một ki-lô-mét, Hội chỉ nhận được $125$ mét. Họ đòi lại tiền của $100$ mét, còn Oliver thì im thin thít.

Nhưng hãy đọc cột cuối cùng từ dưới lên. Dời càng ít thì con số càng tới gần $225$ mét trên một ki-lô-mét. Số của Oliver không sai, nhưng đó chỉ là giá của đoạn dời **đầu tiên**, một đoạn rất ngắn. Dời được nửa ki-lô-mét rồi thì ở chỗ cao nhất mới là $(\frac34;\frac34)$, mũi tên chỉ còn bằng $131{,}25$ lần $(1;1)$, và ở đỉnh núi con số ấy là $0$. Một đoàn tàu lúc này đang chạy $100$ ki-lô-mét một giờ, một giờ nữa chưa chắc đã đi được $100$ ki-lô-mét.

![Hình 2. Độ cao của chỗ cao nhất ứng với từng số c. Đường thẳng là tờ hóa đơn của Oliver, chỉ đúng ở chỗ bắt đầu.](figs/02-vi.svg)

Con số nằm giữa hai mũi tên được gọi là **nhân tử Lagrange** và được viết là $\lambda$, một chữ cái Hy Lạp đọc là "lam-đa". Ở chỗ đặt ghế, $\lambda=225$. Nó cho biết độ cao tốt nhất tăng nhanh chừng nào khi quy định của con đường được nới ra. Ta cứ hình dung nó là một cái giá, như giá tiền ghi trong cửa hàng.

## Vì sao con số ấy là một cái giá

Một con số nằm giữa hai mũi tên mà lại biết việc dời đường đem về bao nhiêu, nghe cứ như ăn may. Cô bé Alice thử bước một bước nhỏ từ cái ghế sang con đường có số $1{,}01$. Bước ấy đi $u$ ki-lô-mét về phía đông và $v$ ki-lô-mét về phía bắc, với $u+v=0{,}01$. Ngọn núi nâng cô lên khoảng

$$225u+225v=225\,(u+v)=225\cdot0{,}01=2{,}25$$

mét. Cô bước về phía đông cũng được, về phía bắc cũng được, chếch ở giữa cũng được. Miễn là bước nhỏ ấy đưa cô sang tới con đường mới thì độ cao thêm được vẫn chừng ấy, vì mũi tên của độ cao là một bội của mũi tên quy định. Bước chân phải làm cho $x+y$ tăng $0{,}01$, và độ cao tăng theo, gấp $225$ lần.

![Hình 3. Ba bước khác nhau từ cái ghế sang con đường đã dời, phóng rất to. Bước nào cũng lên được khoảng 2,25 mét.](figs/03-vi.svg)

Ở $(\frac14;\frac34)$ thì không được như vậy. Tại đó bước về phía đông lên được nhiều hơn bước về phía bắc, nên không con số nào làm giá chung được.

Ta đã bỏ qua những phần lẻ rất nhỏ: trong bảng là $2{,}242$ chứ không phải $2{,}25$. Còn với một quy định bất kỳ, ta phải giả thiết rằng khi đường dời đi thì chỗ cao nhất cũng dời theo một cách trơn tru. Ở đây thì thấy ngay là có, vì chỗ ấy là $(\frac c2;\frac c2)$.

## Bốn bước tìm chỗ xa nhất

Không phải con đường nào cũng dễ tính đến mức chỉ cần thay $y$ bằng $c-x$. Đơn hàng tiếp theo đến từ một cái chợ hình vuông góc tròn. Giữa chợ có cái giếng. Nếu lấy $10$ mét làm đơn vị và tính từ giếng, mép chợ là

$$x^4+y^4=1$$

và người ta muốn biết sợi dây phải dài bao nhiêu để từ giếng với tới được mọi chỗ trên mép chợ. Vậy ta tìm giá trị lớn nhất của $f=x^2+y^2$, tức là bình phương khoảng cách.

![Hình 4. Mép chợ và các vòng tròn quanh giếng. Chúng chạm mép chợ ở giữa các cạnh và ở các góc.](figs/04-vi.svg)

Bước một: có chỗ xa nhất thật không? Mép chợ nằm gọn trong một vùng bị chặn và chứa mọi điểm biên của nó. Trên một tập như thế, hàm liên tục nào cũng có giá trị lớn nhất. Ở Chương 2, một tập như thế gọi là compact: nó giống đồng cỏ tính cả hàng rào.

Bước hai: có chỗ nào mà mũi tên của quy định bằng $0$ không? Mũi tên ấy là $(4x^3;4y^3)$. Nó chỉ bằng $0$ ở cái giếng, mà giếng thì không nằm trên mép chợ.

Bước ba: ở mọi chỗ tốt nhất khác, mũi tên của $f$ phải bằng $\lambda$ lần mũi tên của quy định. Thêm chính quy định nữa, ta có ba phương trình cho ba ẩn $x$, $y$ và $\lambda$:

$$2x=4\lambda x^3\qquad 2y=4\lambda y^3\qquad x^4+y^4=1$$

Nếu cả $x$ lẫn $y$ đều khác $0$ thì hai phương trình đầu cho $x^2=\frac1{2\lambda}$ và $y^2=\frac1{2\lambda}$. Vậy $x^2=y^2$, và quy định cho $x^4=\frac12$. Nếu $x=0$ thì phương trình đầu chỉ nói $0=0$. Khi ấy quy định cho $y$ bằng $1$ hoặc $-1$, và phương trình thứ hai cho $\lambda=\frac12$. Nếu $y=0$ thì cũng vậy, chỉ đổi vai hai số.

Bước bốn: so sánh.

| Chỗ | $\lambda$ | $f=x^2+y^2$ | Khoảng cách tới giếng |
|---|---:|---:|---:|
| giữa các cạnh, như $(1;0)$ | $\frac12$ | 1 | 10 m |
| các góc, như $(0{,}841;\ 0{,}841)$ | $\frac{\sqrt2}2\approx0{,}707$ | $\sqrt2\approx1{,}414$ | khoảng 11,9 m |

Xa nhất là các góc, gần nhất là điểm giữa các cạnh. Một sợi dây $12$ mét là đủ. Ta không cần biết trước nhân tử. Nhân tử cũng là một ẩn như các ẩn khác, và cuối cùng ta đọc nó như một cái giá: nếu mép chợ là $x^4+y^4=1{,}01$ thì giá trị lớn nhất của $f$ tăng khoảng $0{,}707\cdot0{,}01$.

Nhiều cuốn sách gói cả ba phương trình vào một hàm, gọi là **hàm Lagrange** $L=f-\lambda(g-c)$, trong đó $g=c$ là quy định. Độ dốc của nó theo $x$, theo $y$ và theo $\lambda$ cùng bằng $0$ đúng ở những nghiệm của ta. Nhưng đừng đi tìm chỗ cao nhất của $L$. Các nghiệm của ta chỉ là những chỗ bằng phẳng của $L$. Từ một chỗ như thế, $L$ thường lên theo hướng này và xuống theo hướng khác, giống mặt đất ở một cái đèo.

## Con đường có mũi nhọn

Bước hai để làm gì? Ngày trước, ngành đường sắt để lại cho bác sửa đường một con đường theo quy định $y^2=x^3$. Nó từ phía đông chạy vào, thu lại thành một mũi nhọn ở $(0;0)$, rồi theo phía bên kia quay về đông. Chỗ nào trên đường nằm xa nhất về phía tây?

![Hình 5. Con đường có mũi nhọn. Ở ngoài mũi nhọn, quy định có một mũi tên vuông góc với đường. Tại mũi nhọn, quy định không có mũi tên.](figs/05-vi.svg)

Bình phương không bao giờ âm, nên $x^3$ cũng không âm, và mũi nhọn với $x=0$ là chỗ xa nhất về phía tây. Bây giờ thử các phương trình. Ta đo bằng $f=x$, và mũi tên của nó ở đâu cũng là $(1;0)$. Quy định là $y^2-x^3=0$, với mũi tên $(-3x^2;2y)$. Tại mũi nhọn, mũi tên này là $(0;0)$, mà nhân $(0;0)$ với số nào cũng không ra $(1;0)$. Ở đây hệ phương trình vô nghiệm, dù giá trị nhỏ nhất của $f$ nằm ngay tại đó. Ở một chỗ như thế, mũi tên của quy định bằng $0$ nên không có phương, chẳng có gì để so. Vì vậy, những chỗ có mũi tên bằng $0$ phải được tự tay ghi thêm vào danh sách, rồi đem so với các chỗ khác.

Ở những nơi người ta dùng các con số này hằng ngày, chúng thường được gọi là **giá bóng**. Một lò bánh muốn lãi nhiều nhất với số bột, số giờ và cái lò đang có. Mỗi giới hạn ấy có một nhân tử, cho biết thêm một ki-lô-gam bột hay thêm một phút thì lãi thêm được bao nhiêu tiền. Chẳng hạn một ki-lô-gam bột đem về thêm $3$ đồng. Nếu hàng bên cạnh bán một ki-lô-gam giá $2$ đồng thì nên mua thêm, mua cho tới khi nhân tử giảm còn $2$. (Những giới hạn như thế nói "nhiều nhất là". Truyện thứ năm sẽ kể về chúng.)

## Con đường đã đi

![Hình 6. Từ một lá thư đến một phương pháp, rồi trở lại với cái giá.](figs/06-vi.svg)

Hội nhận lại tiền và giữ con đường. Bác sửa đường đóng thêm một tấm biển lên xe.

::: {.verse}
**Dòng chữ nhỏ**

| Bước đầu giá viết ngoài hiên,
| Khách xem cho kỹ, trả tiền thì đi.
| Bước sau giá bớt tức thì,
| Đừng đem giá cũ mà ghi cho tròn.
| Càng lên, giá lại càng mòn,
| Tới ngay trên đỉnh chỉ còn số 0.
:::

Sáng hôm sau, dưới cửa lại có một lá thư thứ hai. Có người đã cưa chéo một cái tháp tròn theo một tấm ván nghiêng, và bây giờ cần biết chỗ cao nhất của mép tháp. Mép tháp ấy phải theo hai quy định cùng một lúc. Vậy con số sẽ thuộc về quy định nào?

## Bí mật toán học

> **Quy tắc nhân tử.** Cho $f$ và $g$ có các đạo hàm riêng liên tục. Giả sử trên tập $g=c$, hàm $f$ có cực đại hoặc cực tiểu địa phương tại $\mathbf a$, và $\nabla g(\mathbf a)\neq\mathbf 0$. Khi đó có đúng một số $\lambda$ sao cho
> $$\nabla f(\mathbf a)=\lambda\,\nabla g(\mathbf a).$$
>
> **Phương pháp.** Kiểm tra rằng có chỗ tốt nhất, chẳng hạn vì tập $g=c$ là compact. Ghi ra những chỗ của tập có $\nabla g=\mathbf 0$. Giải $\nabla f=\lambda\nabla g$ cùng với $g=c$. So sánh giá trị của $f$ ở mọi chỗ tìm được.
>
> **Cái giá.** Gọi $\mathbf a(c)$ là một chỗ tốt nhất ứng với quy định $g=c$, giả sử nó phụ thuộc khả vi vào $c$, và đặt $M(c)=f(\mathbf a(c))$. Ở nơi mà quy tắc nhân tử đúng với số $\lambda(c)$,
> $$M'(c)=\lambda(c).$$

Cách đọc các ký hiệu: $\mathbf a$ là một vị trí có tọa độ $(x;y)$, hoặc có nhiều tọa độ hơn. Tập compact là tập bị chặn và chứa mọi điểm biên của nó, như cánh đồng kể cả hàng rào. $M(c)$ là giá trị tốt nhất mà quy định $c$ cho phép, $M'(c)$ là đạo hàm của nó. Chỉ có nhiều nhất một số $\lambda$, vì hai bội khác nhau của một mũi tên khác $0$ thì khác nhau. Cái giá suy ra từ quy tắc dây chuyền: $M'(c)=\nabla f\cdot\mathbf a'(c)=\lambda\,\nabla g\cdot\mathbf a'(c)$, và vì $g(\mathbf a(c))=c$ đúng với mọi $c$ nên tích vô hướng cuối cùng bằng $1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nhân tử Lagrange $\lambda$ | Con số giữa hai mũi tên | Biến việc chạm thành phương trình |
| $\lambda$ là một cái giá | 2,25 mét cho 10 mét dời đường đầu tiên | Biết nới một quy định thì được gì |
| Giá của đoạn đầu tiên | Tờ hóa đơn của Oliver | Không đem cái giá nhân với cả ki-lô-mét |
| Bốn bước | Sợi dây từ cái giếng | Tìm chỗ tốt nhất và chứng minh |
| Hàm Lagrange | Ba phương trình trong một túi | Nhớ các phương trình |
| Chỗ có mũi tên bằng 0 | Con đường có mũi nhọn | Không bỏ sót một chỗ tốt nhất |

## Thử nghĩ xem

1. Con đường đã tới $c=1{,}5$, và chỗ cao nhất là $(0{,}75;\ 0{,}75)$ ở độ cao $1565{,}625$ mét. Nếu $c$ tăng thêm $0{,}02$ thì độ cao tốt nhất tăng khoảng bao nhiêu? Vì sao nhân với $0{,}5$ thì cẩu thả?
2. Dùng bốn bước để tìm giá trị lớn nhất và nhỏ nhất của $f=x+y$ trên đường tròn $x^2+y^2=2$.
3. Có người viết quy định $x+y=1$ thành $2x+2y=2$. Chỗ cao nhất vẫn ở nguyên. Còn $\lambda$ thì sao?

::: {.answers}
**Lời giải.** 1. Giá ở đó là $131{,}25$ mét trên một ki-lô-mét, nên được khoảng $131{,}25\cdot0{,}02=2{,}625$ mét. Với $0{,}5$ thì phép nhân cho hơn $65$ mét, trong khi từ đó lên đỉnh chỉ còn $1600-1565{,}625=34{,}375$ mét. 2. Đường tròn là compact, và mũi tên $(2x;2y)$ của nó không bằng $0$ ở chỗ nào trên đường tròn. Từ $1=2\lambda x$ và $1=2\lambda y$ suy ra $x=y$. Vậy có hai chỗ: $(1;1)$ với $\lambda=\frac12$ và giá trị $2$, rồi $(-1;-1)$ với $\lambda=-\frac12$ và giá trị $-2$. 3. Mũi tên của quy định trở thành $(2;2)$, nên $\lambda=112{,}5$. Bây giờ nó là giá tính cho mỗi đơn vị của vế phải, lúc mới bắt đầu nâng từ $2$. Một đơn vị ở đó chỉ dời đường đi được một nửa quãng so với trước, nên giá cũng chỉ bằng một nửa.
:::

## Ghi chú lịch sử

**Cái giá cho một xí nghiệp gỗ dán.** Năm 1938, một xí nghiệp gỗ dán ở Leningrad nhờ nhà toán học Leonid Kantorovich giúp đỡ. Tám cái máy phải làm năm loại gỗ dán theo một tỉ lệ định sẵn, mà phòng thí nghiệm của xí nghiệp không tìm ra lịch chạy máy nào cho được nhiều gỗ nhất. Tháng 7 năm 1939, ông in một cuốn sách mỏng về cách tổ chức và lập kế hoạch sản xuất. Về sau, ông chỉ ra rằng việc phân chia những thứ khan hiếm gắn liền với giá của chúng. Người ta ca ngợi ông vì nhiều ý tưởng, trong đó có ý nghĩa kinh tế của các nhân tử: một nhân tử cho biết thêm một giờ chạy máy thì đáng giá bao nhiêu.

*Nguồn: "Leonid Vitalyevich Kantorovich", MacTutor History of Mathematics Archive.*
