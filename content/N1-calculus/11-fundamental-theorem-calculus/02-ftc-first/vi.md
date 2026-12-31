---
title: Giọt nước cuối cùng
form: 2
quote: "Số hai của tôi không có đuôi."
by: "Ông giữ sổ, trước một trang giấy không sai một số nào"
---

Ca cao không phải là mực, nhưng phủ kín trang giấy thì chẳng kém gì mực. Ông giữ sổ đi ăn trưa, đội chiếc mũ thứ ba, chiếc của riêng ông. Alice và Oliver ở lại trông cây bút giúp ông. Oliver trông bút với một cốc ca cao đầy trên tay. Đến lúc cậu dựng được cốc dậy thì trang đầu của sổ Nhanh đã nâu từ ngày 0 đến ngày 4. Đúng lúc ấy có người bấm chuông ở quầy. Đó là người được trạm âu sai đến, và anh ta đang vội. "Cho tôi xin lưu lượng lúc hết ngày thứ hai," anh ta nói.

Con số ấy nằm trên chính trang này. Một tiếng nữa ông giữ sổ mới về. Sổ Nhiều thì ở phòng bên kia, khô ráo, sạch sẽ, nhưng trong đó không có lưu lượng. Trong đó chỉ có lượng nước đã trôi qua.

Sổ Nhanh mất chữ rồi, liệu có tìm lại được từ sổ Nhiều không?

## Sang bên kia hành lang

Alice kẹp cuốn sổ ướt dưới nách, mang qua hành lang sang phòng phía tây. Từ ngày có kho lưu trữ, chưa ai làm thế. Giáo sư Abel cũng chỉ áp hai bản chép lên cửa kính. Bây giờ chính hai cuốn sổ nằm cạnh nhau.

Trang giấy khô là đường cong của truyện trước. Tính đến thời điểm $x$ đã có $F(x)=x+\frac{x^2}4$ triệu mét khối trôi qua, miễn là $x$ không quá 4.

Oliver tìm ngày 2 và thấy 3 triệu. Cậu làm phép chia: 3 triệu trong 2 ngày, vậy lưu lượng là 1,5. Người của trạm âu đã giơ sẵn bút chì thì Alice hỏi: thế sáng ngày đầu tiên con sông làm gì? Sáng ấy sông chảy chậm. Suốt hai ngày lưu lượng cứ tăng lên, và 1,5 là trung bình của cả giờ chậm lẫn giờ nhanh. Anh kia có hỏi trung bình đâu. Anh ta hỏi lúc hết ngày thứ hai, mà nước của sáng ngày đầu thì đã ra biển từ lâu.

![Hình 1. Một trang của sổ Nhiều. Đường nét đứt leo 1,5 mỗi ngày, là trung bình của hai ngày đầu. Đường sẫm leo dốc đúng bằng đường cong tại ngày 2.](figs/01-vi.svg)

Vậy ta chỉ hỏi chỗ nước cuối cùng. Phần nào của lượng nước đã đến ngay quanh ngày 2? Lấy quãng thời gian $h$ sau ngày 2. Nước trôi qua trong quãng ấy là $F(2+h)-F(2)$. Với một phần mười ngày, đó là $3{,}2025-3$, tức là 0,2025 triệu. Chia cho một phần mười, ta được 2,025 triệu một ngày.

| Quãng $h$ sau ngày 2 (ngày) | Nước trong quãng ấy | Chia cho $h$ |
|---:|---:|---:|
| 1 | 2,25 | 2,25 |
| 0,5 | 1,0625 | 2,125 |
| 0,1 | 0,2025 | 2,025 |
| 0,01 | 0,020025 | 2,0025 |

Cột cuối tiến về 2. Nhìn từ phía bên kia cũng thế: một phần mười ngày ngay trước ngày 2 cho 1,975. Ta đã gặp việc này ở Chương 7. Lấy mức thay đổi chia cho quãng thời gian, quãng ngày một ngắn, thì đi đến **đạo hàm** $F'(2)$, và trên đường cong, đó là độ dốc tại chỗ ấy. Đạo hàm của sổ Nhiều tại ngày 2 là 2, và số đã bị che trong sổ Nhanh cũng là 2. Người của trạm âu ghi lại rồi chạy đi.

Điều vừa xảy ra có tên hẳn hoi. Đó là phần thứ nhất của **định lý cơ bản của giải tích**: tại mỗi điểm mà $f$ liên tục, hàm tích phân tăng nhanh đúng bằng $f$ ở đó.

## Vì sao phải là 2

Bảng số tiến về 2 có khi chỉ là tình cờ. Ta nhìn thẳng vào dải nước cuối cùng xem sao.

![Hình 2. Dải nước ngay sau ngày 2, rộng nửa ngày, vẽ phóng to. Lượng nước trong dải nằm giữa hai hình chữ nhật: một hình cao bằng lưu lượng thấp nhất, 2, và một hình cao bằng lưu lượng cao nhất, 2,25.](figs/02-vi.svg)

Trong nửa ngày sau ngày 2, lưu lượng ít nhất là 2 và nhiều nhất là 2,25. Vậy nước trong dải ít nhất là $2\cdot0{,}5$ và nhiều nhất là $2{,}25\cdot0{,}5$. Đem chia cho chiều rộng 0,5 thì chiều rộng biến mất. Thương nằm giữa 2 và 2,25. Trong bảng ghi 2,125.

Chiều rộng nào thì cũng vậy. Lượng nước chia cho $h$ bị kẹp giữa lưu lượng thấp nhất và lưu lượng cao nhất của dải. Dải mỏng đi thì hai số ấy xích lại gần nhau, vì quanh ngày 2 lưu lượng gần bằng 2. Bạn đưa ra một sai số, chẳng hạn 0,01. Lưu lượng là $1+\frac t2$, nên nó chỉ thay đổi bằng nửa quãng thời gian trôi qua. Tôi đáp bằng 0,02 ngày, chừng nửa tiếng, vì trong quãng ấy lưu lượng thay đổi $\frac{0{,}02}2=0{,}01$. Với những dải không rộng hơn thế, ở bên phải hay bên trái ngày 2, thương lệch khỏi 2 nhiều nhất là 0,01.

Toàn bộ lý do chỉ có thế, và không cần đến đường thẳng nào. Chỉ cần lưu lượng ở gần một điểm thì gần bằng lưu lượng tại chính điểm ấy. Đó là nghĩa của từ **liên tục**.

::: {.verse}
**Sổ Nhiều tự kể**

| Tôi to được chừng này
| Là nhờ bao ngày trước.
| Còn lớn nhanh từng bước,
| Phải hỏi nước hôm nay.
|
| Nước qua ít hay nhiều,
| Tôi cứ theo đúng thế:
| Sổ Nhanh ghi hai nhé,
| Tôi leo dốc bấy nhiêu.
:::

## Cả trang giấy

Tại ngày 2 làm được thì ở mọi chỗ khác trên trang giấy nâu cũng làm được. Lấy một thời điểm $x$ bất kỳ trong bốn ngày đầu và một quãng ngắn $h$. Đến $x+h$ lượng nước là $x+h+\frac{(x+h)^2}4$, mà $(x+h)^2$ bằng $x^2+2xh+h^2$. Trừ đi lượng nước đến $x$, tức là $x+\frac{x^2}4$, thì còn lại nước trong dải:

$$F(x+h)-F(x)=h+\frac{2xh+h^2}4$$

Chia cho $h$ thì được $1+\frac x2+\frac h4$. Khi $h$ tiến về 0, còn lại

$$F'(x)=1+\frac x2$$

Đây chính là trang giấy bị ca cao che mất. Oliver lấy một tờ sạch, một cái thước với cây bút của ông giữ sổ, rồi chép lại từ đầu.

![Hình 3. Ở trên là trang của sổ Nhiều. Từ mỗi chấm, tiếp tuyến đi sang phải một ngày và leo lên đúng bằng độ dốc. Ở dưới là trang sổ Nhanh do Oliver chép lại. Độ dốc ở trên là độ cao ở dưới.](figs/03-vi.svg)

| Hết ngày | Sổ Nhiều | Độ dốc tại đó | Chép lại vào sổ Nhanh |
|---:|---:|---:|---:|
| 0 (lúc đầu) | 0 | 1 | 1 |
| 1 | 1,25 | 1,5 | 1,5 |
| 2 | 3 | 2 | 2 |
| 3 | 5,25 | 2,5 | 2,5 |
| 4 | 8 | 3 | 3 |

Với ngày 4, trang này chỉ có nước của những ngày trước. Nước của những ngày sau nằm ở trang kế tiếp. Trang ấy vẫn khô, và tính theo trang ấy thì độ dốc tại ngày 4 cũng là 3.

## Điều sổ Nhiều không nói được

Trang nào cũng làm được thế ư? Hai bạn thử trang cuối, chỗ nước quay đầu ở ngày 8. Trước ngày 8 độ dốc tiến về 1, sau ngày 8 độ dốc là $-1$. Đường cong gãy góc ở đó, mà chỗ gãy góc thì không có đạo hàm. Sổ Nhiều vẫn kể được sổ Nhanh đã ghi gì ngay trước và ngay sau ngày 8. Còn đúng lúc nhảy bậc cây bút ghi gì thì sổ Nhiều không kể được.

![Hình 4. Sổ Nhiều quanh ngày 8. Nhìn từ bên trái độ dốc là 1, nhìn từ bên phải là trừ 1. Tại chỗ gãy góc có hai câu trả lời.](figs/04-vi.svg)

Lại có một lỗi mà sổ Nhiều chẳng hề hay biết. Trong lúc vội, Oliver chép số 2,5 của cuối ngày 3 mà quên dấu phẩy. Trên giấy, trong đúng một thời điểm, sông chảy với lưu lượng 25. Alice tính xem việc đó làm sổ Nhiều thay đổi bao nhiêu. Một thời điểm có chiều rộng 0, và 0 nhân 25 bằng 0. Vậy là không thay đổi gì, độ dốc tại ngày 3 vẫn là 2,5, mực ghi gì thì ghi. Oliver thêm dấu phẩy vào.

![Hình 5. Một số chép sai, tại một thời điểm. Sổ Nhanh có một chấm ở mức 25. Mức ấy cao vượt hẳn ra ngoài tờ giấy, nên đường nối bị ngắt quãng. Sổ Nhiều vẫn là đường cong cũ.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Từ dải nước cuối cùng đến độ dốc. Cuối đường có ngã ba: sổ Nhiều kể được gì còn tùy sổ Nhanh ra sao tại chỗ ấy.](figs/06-vi.svg)

::: {.verse}
**Hai chỗ ngoại lệ**

| Nhanh mà nhảy bậc giữa chừng
| Thì Nhiều gãy góc, ngập ngừng hai bên:
| Một bên một dốc, chẳng liền,
| Ngay nơi góc gãy chẳng nên một lời.
| Nhanh sai một số mà thôi,
| Nhiều đâu hay biết, vẫn ngồi lặng im:
| Một thời điểm, nước im lìm,
| Chưa qua một giọt, biết tìm dấu đâu.
:::

Ông giữ sổ ăn trưa về, đổi mũ. Ông dò trang giấy sạch từ trên xuống dưới, và số nào cũng đúng. Rồi ông lấy kính ra, dò lại lần nữa. Đúng thì đúng, ông bảo, nhưng không phải chữ của tôi. Số hai của tôi không có đuôi. Oliver nhìn xuống giày mình, và trên giày cũng có ca cao.

Ông giữ sổ không giận. Có điều đã đến hạn nộp tổng lượng nước của cả tháng Ba, nên ông đặt trước mặt Oliver một hộp bút chì, ba mươi mốt cây, mỗi ngày cắt dải mòn một cây. Oliver chậm rãi gọt cây thứ nhất, mắt nhìn sang bên kia hành lang. Biết đâu cuốn sổ khô cũng biết điều gì đó về những phép cộng.

## Bí mật toán học

> **Phần thứ nhất của định lý cơ bản của giải tích.** Cho $f$ khả tích trên đoạn $[a,b]$ và $\displaystyle F(x)=\int_a^x f(t)\,dt$. Nếu $f$ liên tục tại điểm $c$ thuộc $[a,b]$ thì $F$ khả vi tại $c$ và $F'(c)=f(c)$. Tại hai đầu $a$ và $b$, đây là đạo hàm một phía.
>
> **Với hàm số liên tục.** Nếu $f$ liên tục trên $[a,b]$ thì $F'(x)=f(x)$ với mọi $x$ thuộc $[a,b]$. Do đó mỗi hàm số liên tục đều là đạo hàm của một hàm số, chính là hàm tích phân của nó.
>
> **Khi cận thay đổi.** Nếu $f$ liên tục thì tích phân từ $x$ đến $b$ có đạo hàm $-f(x)$. Nếu cận trên là $u(x)$ và $u$ khả vi thì tích phân từ $a$ đến $u(x)$ có đạo hàm $f(u(x))\cdot u'(x)$.

Cách đọc các ký hiệu: **khả vi** tại $c$ nghĩa là thương $\frac{F(c+h)-F(c)}h$ có giới hạn khi $h$ tiến về 0, và giới hạn ấy là $F'(c)$.

Vì sao điều này đúng: cho sai số $\varepsilon>0$. Vì $f$ liên tục tại $c$ nên có $\delta>0$ sao cho $f(t)$ lệch khỏi $f(c)$ nhiều nhất là $\varepsilon$ với mọi $t$ thuộc $[a,b]$ cách $c$ dưới $\delta$. Với $0<h<\delta$, dải từ $c$ đến $c+h$ khi ấy có diện tích nằm giữa $(f(c)-\varepsilon)h$ và $(f(c)+\varepsilon)h$. Chia cho $h$ thì thấy thương lệch khỏi $f(c)$ nhiều nhất là $\varepsilon$. Với $-\delta<h<0$, ta lấy dải từ $c+h$ đến $c$. Dải này rộng $-h$, còn $F(c+h)-F(c)$ là số đối của diện tích. Hai dấu trừ triệt tiêu nhau, và kết quả vẫn như trên.

Khi cận thay đổi: tích phân từ $x$ đến $b$ là $F(b)-F(x)$, trong đó số hạng đầu là một số cố định. Tích phân từ $a$ đến $u(x)$ là $F(u(x))$. Theo quy tắc ở Chương 7, đạo hàm của hàm hợp bằng độ dốc bên ngoài nhân với độ dốc bên trong, và ta được quy tắc trên. Chẳng hạn cho cận trên là $2x$. Khi $x$ tăng thêm $h$, cận trên đi thêm $2h$, nên dải mới rộng gấp đôi. Lượng nước tăng với tốc độ $f(2x)\cdot2$.

Định lý còn có ích ở những chỗ không có công thức. Lấy $f(t)=\sqrt{1+t^4}$. Diện tích từ 0 đến $x$ dưới đường này không có công thức nào ghép từ các hàm số ta đã biết. Điều này ta tạm tin, vì chứng minh rất dài. Thế nhưng ta biết diện tích lớn nhanh bao nhiêu: tại $x=1$, tốc độ là $\sqrt2$, chừng 1,41.

Nếu $f$ không liên tục tại $c$ thì định lý không nói gì về điểm ấy. $F$ có thể gãy góc, như ở ngày 8. $F$ cũng có thể có đạo hàm khác $f(c)$, như ở chỗ chép sai.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $F'(c)=f(c)$ | Chỉ giọt nước cuối cùng cho biết tổng lớn nhanh bao nhiêu | Tìm lại sổ Nhanh từ sổ Nhiều |
| Trung bình không phải là tốc độ | 1,5 cho cả hai ngày, 2 vào lúc cuối | Đừng lấy cả lượng nước chia cho cả thời gian |
| Kẹp giữa thấp nhất và cao nhất | Một dải nước giữa hai hình chữ nhật | Hiểu vì sao điều này đúng với mọi hàm số liên tục |
| Nhảy bậc thành gãy góc | Hôm nước quay đầu | Biết chỗ nào không có đạo hàm |
| Một số chép sai không để lại dấu vết | Số 25 quên dấu phẩy | Đừng đòi hỏi ở tích phân nhiều quá |
| Không có công thức | $\sqrt{1+t^4}$ | Vẫn biết tốc độ, dù diện tích không có công thức |

## Thử nghĩ xem

1. Một dòng nước có lưu lượng $f(t)=t(4-t)$ kể từ $t=0$. Với $x$ từ 0 đến 6, lượng nước $F(x)=\int_0^x f(t)\,dt$ lớn nhất ở đâu? Bạn không cần tìm $F$.
2. Cho $G(x)=\int_0^{x^2}\bigl(1+\frac t2\bigr)dt$ với $x$ từ 0 đến 2. Tìm $G'(1)$ bằng quy tắc khi cận thay đổi. Sau đó tính $G(x)$ rồi kiểm tra lại.
3. Oliver nói: "Nếu $F'(c)$ tồn tại thì nó bằng $f(c)$." Hãy tìm trong truyện một chỗ cho thấy cậu nói sai.

::: {.answers}
**Lời giải.** 1. Tốc độ của $F$ là $f$. Tốc độ này dương trong khoảng từ 0 đến 4 và âm sau 4. Vậy $F$ leo lên đến 4 rồi đi xuống, và lượng nước lớn nhất là tại $x=4$. 2. Cận trên là $u(x)=x^2$ với $u'(x)=2x$. Do đó $G'(x)=\bigl(1+\frac{x^2}2\bigr)2x=2x+x^3$ và $G'(1)=3$. Kiểm tra: $G(x)=x^2+\frac{x^4}4$ có đạo hàm $2x+x^3$. 3. Chỗ chép sai: với $f(3)=25$ thì đạo hàm $F'(3)$ vẫn tồn tại và bằng 2,5.
:::

## Ghi chú lịch sử

**Ai thấy trước?** Suốt một thời gian dài, người ta nghiên cứu riêng rẽ hai phép tính, một cho diện tích và một cho tiếp tuyến. Cuốn *Geometriae pars universalis* của James Gregory, in ở Padua năm 1668, có chứng minh đầu tiên được biết đến rằng phép này ngược với phép kia. Isaac Barrow, người có tập bài giảng hình học ra đời năm 1670, cũng biết điều đó, dù ông chưa bao giờ phát biểu thành một định lý. Isaac Newton thì đã phát biểu đầy đủ trong một tập bản thảo tháng 10 năm 1666. Nhiều nhà toán học được xem bản thảo ấy, nhưng hồi đó nó không được in.

*Nguồn: J. J. O'Connor và E. F. Robertson, "James Gregory" và "A history of the calculus", MacTutor History of Mathematics, Đại học St Andrews.*
