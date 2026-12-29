---
title: Quyển sổ cái của những cánh cổng
form: 2
---

Ông Edmund có một quyển sổ cái nặng đến nỗi có lần người ta mượn về để chặn chân lều. Thứ gì vào cửa hàng thì ghi bên trái, thứ gì ra thì ghi bên phải, và cuối mỗi trang hai bên phải bằng nhau. Hôm nào không bằng thì hôm ấy ông Edmund bỏ cơm.

Nay ông dành hẳn một trang cho những cánh cổng. Ông không đếm mũi tên, vì đếm đến bao giờ cho hết. Ông đếm số hướng.

| Cổng | Đi vào | Biến mất | Đi ra |
|---|---:|---:|---:|
| Ép bẹp, $(x,y,z)\mapsto(x,y)$ | $3$ | $1$ | $2$ |
| Cái cân, $(x,y)\mapsto x+y$ | $2$ | $1$ | $1$ |
| Cổng bên cửa sổ, $(x,y)\mapsto(x+y,\ 2x+2y)$ | $2$ | $1$ | $2$ |

Dòng thứ nhất khớp, dòng thứ hai cũng khớp. Nhưng cổng bên cửa sổ nhận vào hai hướng, đã nuốt mất một, mà gian phòng phía sau lại có đủ hai. Thế là ra dư một hướng. Oliver đi tìm xem có lỗ thủng nào để nó chui vào hay không, còn ông Edmund thì bỏ cơm.

Sổ ghi nhầm, hay có một cánh cổng biết làm ra của cải từ tay không?

## Đếm số hướng thế nào cho đúng

Đường thẳng có một hướng: chỉ cần một mũi tên, kéo dài hoặc quay ngược lại, là đến được mọi chỗ. Mặt phẳng cần hai mũi tên không cùng nằm trên một đường thẳng, căn phòng cần ba. Một bộ mũi tên dựng được mọi mũi tên của không gian, trong đó không mũi tên nào dựng được từ những cái còn lại, gọi là một **cơ sở** của không gian ấy. Mọi cơ sở của cùng một không gian đều có số mũi tên bằng nhau, và số ấy gọi là **số chiều**, viết là $\dim$. Ông Edmund ghi ba hướng đi vào, tức là $\dim=3$.

Alice cầm bút chì ra chỗ cửa sổ. Mũi tên $(1,0)$ ra thành $(1,2)$. Mũi tên $(0,1)$ cũng ra thành $(1,2)$. $(2,0)$ ra $(2,4)$, còn $(3,1)$ ra $(4,8)$. Cô đẩy suốt nửa tiếng, rồi vẽ lại những gì mình thấy.

![Hình 1. Những mũi tên đi ra từ cổng bên cửa sổ. Phòng phía sau là cả một mặt phẳng, nhưng mũi tên nào cũng rơi xuống cùng một đường thẳng.](figs/01-vi.svg)

Số thứ hai lúc nào cũng gấp đôi số thứ nhất. Sau cổng có cả một mặt phẳng, mà cổng chỉ dùng có một đường. Ông Edmund đã đo gian phòng, trong khi phải đo những gì thật sự đi vào phòng. Vậy là sổ ghi nhầm.

Để không nhầm lần nữa, ta cần hai cái tên. Số chiều của ảnh gọi là **hạng** của cổng. Số chiều của hạt nhân gọi là **số khuyết**. Cổng bên cửa sổ có hạng $1$. Số khuyết cũng bằng $1$, vì những mũi tên biến mất là đúng các mũi tên $(t,-t)$. Dòng ấy phải ghi là $2=1+1$, và thế là khớp. Cổng tuyến tính nào nhận vào một số hữu hạn hướng cũng đều như vậy:

$$\dim V=\text{số khuyết}+\text{hạng}$$

Đó là **định lý về hạng và số khuyết**. Thứ gì đã đi vào thì hoặc biến mất, hoặc đi ra, miễn là ta đếm theo hướng, và nhìn vào ảnh chứ đừng nhìn vào bề rộng của gian phòng. Ông Edmund ăn liền hai bát xúp.

## Vì sao sổ luôn khớp

Oliver muốn xem điều đó ở một cánh cổng có gì để giấu. Cổng kế tiếp gói hai số đầu làm một:

$$Q(x,y,z)=(x+y,\ z)$$

Cậu gửi qua ba mũi tên nằm trên ba trục, $(1,0,0)$, $(0,1,0)$ và $(0,0,1)$. Chúng ra thành $(1,0)$, $(1,0)$ và $(0,1)$. Không cái nào ra thành số không.

"Vậy là ở đây chẳng mất gì," cậu nói, "ba hướng cùng đi ra một mặt phẳng."

Mặt phẳng làm gì đủ chỗ cho ba hướng. Rắc rối ở chỗ hướng bị biến mất, $(1,-1,0)$, nằm chéo giữa hai trục, và không mũi tên nào trong ba mũi tên kia chỉ theo hướng đó. Vì thế Alice nhìn cánh cổng trước rồi mới chọn mũi tên. Cô bắt đầu bằng mũi tên sẽ biến mất, sau đó thêm dần những cái khác cho đến khi dựng được cả căn phòng:

| Mũi tên trong cơ sở | Đi ra thành |
|---|---|
| $(1,-1,0)$ | $(0,0)$, biến mất |
| $(1,0,0)$ | $(1,0)$ |
| $(0,0,1)$ | $(0,1)$ |

![Hình 2. Một cơ sở chọn riêng cho cánh cổng này. Mũi tên đầu biến mất, hai mũi tên kia trở thành một cơ sở của ảnh.](figs/02-vi.svg)

Bây giờ chỉ việc đếm. Ba mũi tên vào, một biến mất, hai cái đi ra theo hai hướng khác nhau. Cổng nào cũng làm được như thế. Lấy một cơ sở của hạt nhân, giả sử có $k$ mũi tên, rồi thêm $r$ mũi tên nữa cho thành cơ sở của không gian nguồn. $k$ mũi tên đầu ra thành số không. Ta phải thấy rằng $r$ mũi tên kia đi ra thành một cơ sở của ảnh, và có hai việc cần kiểm tra.

Chúng đủ dùng. Vật nào đi vào cũng ghép được từ cả bộ mũi tên. Phần thuộc hạt nhân biến mất, nên thứ đi ra chỉ còn ghép từ $r$ kết quả kia. Với cổng này, $(2,3,7)$ bằng $-3(1,-1,0)+5(1,0,0)+7(0,0,1)$, và đi ra thành $5(1,0)+7(0,1)=(5,7)$.

Không cái nào thừa. Giả sử có một cách ghép $r$ kết quả ấy ra số không mà các hệ số không đồng thời bằng $0$. Thế thì cũng cách ghép ấy ở trước cổng sẽ biến mất, tức là thuộc hạt nhân. Nhưng như vậy thì ghép được nó từ $k$ mũi tên đầu, mà trong một cơ sở thì không mũi tên nào dựng được từ những cái còn lại.

Vậy $k$ hướng biến mất, $r$ hướng đi ra, và $k+r$ là số chiều của những gì đi vào.

## Những điều sổ biết trước

Ông Edmund nhận ra rằng có thể ghi trước một dòng trong sổ khi chưa thấy cổng làm gì cả.

![Hình 3. Mỗi thanh là phần đi vào. Phần đậm biến mất, phần nhạt đi ra. Khung nét đứt là cỡ của không gian phía sau cổng.](figs/03-vi.svg)

Từ căn phòng ra mặt phẳng thì ít nhất một hướng phải biến mất, vì chỉ ra được nhiều nhất hai. Từ mặt phẳng vào căn phòng thì ít nhất một hướng của phòng bị bỏ trống, vì chỉ có hai hướng đi vào. Có người bảo bạn rằng một cánh cổng nhận những dãy $100$ số và các kết quả trải ra $30$ hướng, thế là bạn biết có $70$ hướng biến mất, dù chưa nhìn thấy hướng nào trong số đó.

Hay nhất là cánh cổng có hai bên cùng số chiều $n$. Nếu không mất gì thì cả $n$ hướng đi ra và lấp đầy phía bên kia. Nếu phía bên kia đầy thì đã có $n$ hướng đi ra, chẳng còn hướng nào để mất. Với cổng như vậy, **đơn ánh** và **toàn ánh** là một, chỉ cần kiểm tra một trong hai. Hai bên khác số chiều thì không được thế. Cổng trải bức vẽ xuống sàn chẳng làm mất gì mà vẫn để trống gần hết căn phòng.

## Một đường cong qua ba điểm

Quyển sổ này còn làm được việc khác. Cho ba điểm, chẳng hạn ở các vị trí $0$, $1$ và $2$, có phải lúc nào cũng có một đường $y=a+bx+cx^2$ đi qua cả ba không? Cánh cổng ở đây nhận đường cong $p$ và trả lại ba độ cao $(p(0),p(1),p(2))$. Mỗi đường cong loại này cho bởi ba số, nên có ba hướng đi vào, và phía bên kia cũng là ba độ cao. Hai bên bằng nhau.

Thứ gì biến mất? Một đường cong bằng $0$ ở ba vị trí. Nhưng đường loại này, nếu không phải chính đường $y=0$, thì cắt đường $y=0$ nhiều nhất ở hai chỗ. Vậy ngoài số không ra thì chẳng có gì biến mất. Số khuyết là $0$, hạng là $3$, và bộ ba độ cao nào cũng đi ra từ đúng một đường cong. Chưa tìm mà ta đã biết chắc là có. Với ba độ cao $1$, $0$, $3$, đường ấy là $y=1-3x+2x^2$.

![Hình 4. Đường duy nhất thuộc loại này đi qua ba điểm.](figs/04-vi.svg)

## Hàng người không có cuối

Ông Edmund ưng quyển sổ đến mức muốn đem ra tính cả hàng người đứng đợi trước cửa tiệm. Ngày thường thì cũng được. Nhưng hôm ấy hàng người có đầu mà không có cuối.

::: {.verse}
**Hàng người không có cuối**

| Hàng người dài vô tận,
| Thêm ông khách mới vào.
| "Ai cũng lùi một bước!"
| Đầu hàng trống, lạ sao.
|
| Chẳng ai bỏ ra về,
| Chẳng ai vào trong cửa,
| Mà ngay trước mắt ta
| Thừa ra thêm chỗ nữa.
|
| Hàng có cuối thì đếm,
| Vào ra khớp tới cùng.
| Hàng không cuối, đừng đếm:
| Sổ nào cũng như không.
:::

Cánh cổng trong bài thơ nhận một dãy số dài vô tận và đẩy cả dãy lùi một chỗ: $(x_1,x_2,x_3,\ldots)$ thành $(0,x_1,x_2,\ldots)$. Hai điều đều được giữ. Chỉ có dãy toàn số không là biến mất, và hai bên cổng là cùng một không gian. Vậy mà phía bên kia không đầy, vì kết quả nào cũng có số $0$ đứng đầu. "Không mất gì" và "không bỏ trống chỗ nào" ở đây đã rời nhau ra. Phần chứng minh bắt đầu bằng một cơ sở đếm được đến cái cuối cùng, mà ở đây thì không có cơ sở như thế. Vì vậy định lý đòi không gian nguồn phải có số chiều hữu hạn.

![Hình 5. Ai cũng lùi một chỗ. Không ai biến mất, và chỗ đầu tiên bỏ trống.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Một dòng trong sổ, đúng với mọi cổng tuyến tính nhận vào một số hữu hạn hướng.](figs/06-vi.svg)

Chẳng có cánh cổng nào làm ra của cải từ tay không. Chỉ có một người đi đo gian phòng mà quên đo thứ đi vào phòng. Ông gạch số $2$, viết số $1$ thật ngay ngắn, rồi để Alice ghi xuống dưới:

::: {.verse}
**Khóa sổ**

| Vào bao nhiêu hướng, ghi xong,
| Trừ đi số hướng hóa không mất rồi.
| Số còn lại đúng mười mươi
| Bằng bao nhiêu hướng tới nơi bên kìa.
:::

Ăn xúp xong, ông Edmund nảy ra ý mới. Ông sẽ soạn một cuốn danh mục để muốn biết mũi tên nào qua cổng thành gì thì cứ việc tra. Đến tối ông đã viết hết ba quyển, mà vẫn còn ở những mũi tên dài một bước. Có cách nào chép cả một cánh cổng vào một mẩu giấy nhỏ không?

## Bí mật toán học

> **Hạng và số khuyết.** Với ánh xạ tuyến tính $T:V\to W$, **hạng** là $\operatorname{rank}T=\dim(\operatorname{im}T)$ và **số khuyết** là $\dim(\ker T)$.
>
> **Định lý về hạng và số khuyết.** Nếu $V$ có số chiều hữu hạn thì
>
> $$\dim V=\dim(\ker T)+\dim(\operatorname{im}T).$$
>
> **Hệ quả.** Nếu $\dim V>\dim W$ thì $T$ không đơn ánh. Nếu $\dim V<\dim W$ thì $T$ không toàn ánh. Nếu $\dim V=\dim W$ và cả hai hữu hạn thì $T$ là đơn ánh khi và chỉ khi $T$ là toàn ánh.

Ở đây $V$ là không gian những thứ đi vào, $W$ là gian phòng phía bên kia, $\ker T$ là tất cả những gì đi ra thành số không, $\operatorname{im}T$ là tất cả những gì đi ra. Số chiều của $W$ không có mặt trong định lý. Nó chỉ đặt ra một giới hạn, vì ảnh nằm trong $W$. Nhiều giáo trình gọi định lý này là định lý về số chiều của hạt nhân và ảnh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số chiều | Cần mấy mũi tên thì dựng được không gian | Đếm những thứ không thể đếm từng cái |
| Hạng | Một đường thẳng trong gian phòng rộng | Biết thật ra có bao nhiêu thứ đi ra |
| Số khuyết | Phần đậm của thanh | Biết mất bao nhiêu |
| Định lý | Trang sổ có hai bên bằng nhau | Biết số này thì suy ra số kia |
| Hai bên cùng số chiều | Thanh và khung dài bằng nhau | Kiểm tra một điều, được cả hai |
| Không gian vô tận | Hàng người lùi một bước | Nhớ rằng muốn đếm thì phải có cuối |

## Thử nghĩ xem

1. Một cánh cổng nhận những dãy năm số và trả lại những dãy ba số. Số khuyết nhỏ nhất là bao nhiêu, lớn nhất là bao nhiêu?
2. Cổng độ dốc nhận các đa thức $a+bx+cx^2+dx^3$ và trả lại cũng những đa thức loại ấy. Hạng và số khuyết là bao nhiêu? Lấy độ dốc của độ dốc, rồi lấy tiếp nữa, thì hai số ấy thay đổi ra sao?
3. Có thể dùng một cổng tuyến tính từ căn phòng ra mặt phẳng để giấu một điều bí mật, sao cho người bạn biết rõ cánh cổng luôn tìm lại được không?

::: {.answers}
**Lời giải.** 1. Hạng ít nhất là $0$ và nhiều nhất là $3$, nên số khuyết nhiều nhất là $5$ và ít nhất là $2$. Số khuyết $5$ là của cánh cổng nuốt hết mọi thứ. 2. Bốn hướng đi vào. Các hằng số biến mất nên số khuyết là $1$ và hạng là $3$. Lấy hai lần thì được $2$ và $2$, ba lần thì $3$ và $1$, đến lần thứ tư thì mất sạch: $4$ và $0$. Tổng lúc nào cũng là $4$. 3. Không. Ít nhất một hướng biến mất, nên có những bí mật khác nhau đi ra giống hệt nhau, và không ai biết được là bí mật nào. Muốn bạn mình tìm lại được thì cổng phải là đơn ánh, mà như vậy phía bên kia cần ít nhất ba chiều.
:::

## Ghi chú lịch sử

**Hai cái tên trong một năm.** Chữ *nullity*, tức số khuyết, có mặt năm 1884 trong những bài giảng mà James Joseph Sylvester đăng trên tạp chí toán học Hoa Kỳ. Cũng năm ấy, khi viết về một định lý của Sylvester, Arthur Buchheim đặt tên *null space* cho tất cả những gì một ma trận đưa về không, và nói rõ không gian ấy có bao nhiêu chiều. Buchheim dạy ở một trường trung học tại Manchester. Ông viết 24 bài báo và mất năm 1888, khi mới 29 tuổi. Phần đậm của các thanh trong truyện này chính là thứ ông và Sylvester đã đếm.

*Nguồn: Jeff Miller và các cộng tác viên, "Những lần dùng sớm nhất của một số từ toán học (N)", kho tư liệu lịch sử toán học MacTutor; N. Higham, "Arthur Buchheim (1859-1888)", nhigham.com, 2013.*

**Nhà toán học viết sách kế toán.** Arthur Cayley làm luật sư ở London 14 năm, và trong thời gian ấy viết khoảng 250 bài báo toán học. Về sau ông là giáo sư ở Cambridge. Năm 1894, gần cuối đời, ông in một cuốn sách mỏng giá sáu xu, nhan đề "Các nguyên tắc của kế toán kép". Trong sổ kế toán kép, mỗi khoản tiền được ghi hai lần, nên hai bên sổ phải bằng nhau. Nếu gặp cuốn ấy, ông Edmund sẽ trả sáu xu ngay, rồi đem sách ra cân hai lần.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Arthur Cayley", kho tư liệu lịch sử toán học MacTutor.*
