---
title: Đến giờ đã trôi qua bao nhiêu
form: 2
quote: "Cái 'bây giờ' của ông đã đến nơi. Xin cho biết đó là 'bây giờ' nào."
by: "Ông giữ sổ, thư gửi trạm âu"
---

Bức thư chỉ có một dòng, mà lại quên đề ngày. *Đến bây giờ nước đã trôi qua bao nhiêu rồi?* Thư gửi từ trạm âu thuyền, nơi tàu bè chờ nước lên xuống và ai cũng vội, đến ông giữ sổ của kho lưu trữ bên sông.

Ông giữ sổ có đủ mọi thứ cần dùng. Phòng phía đông của kho để cuốn **sổ Nhanh**. Cạnh sổ có một cây bút gắn vào chiếc phao, ngày đêm ghi xem nước sông chảy nhanh bao nhiêu. Phòng phía tây để cuốn **sổ Nhiều**, dành cho lượng nước đã trôi qua, và cuốn này còn trắng tinh. Ông là trưởng cả hai phòng, mỗi phòng ông đội một chiếc mũ. Thế là ông đội mũ thứ nhất, cắt dòng nước mấy ngày đầu tháng Ba thành từng dải như ở Chương 10, rồi cộng lại. Sau đó ông đổi mũ, chép tổng vào giấy và gửi cho trạm âu. Ông đoán "bây giờ" là trưa hôm thứ Hai, và ghi luôn điều đó bên cạnh con số. Tấm thiếp quay về, có một chữ viết đè lên: *Sai.* Ông thử sang thứ Ba. *Sai.* Lúc Alice và Oliver ghé vào sưởi nhờ, ông đang cắt dải cho lần đoán sau, ba tấm thiếp trước nằm xếp bên cạnh.

Làm sao trả lời được khi không biết phải tính đến lúc nào?

## Một trang của sổ Nhanh

Sổ đếm thời gian bằng ngày, bắt đầu từ nửa đêm đầu tiên của tháng Ba, nên ngày 4 nghĩa là lúc hết ngày thứ tư. **Lưu lượng** là lượng nước chảy qua trong một đơn vị thời gian, ở đây tính bằng triệu mét khối một ngày. Một triệu mét khối một ngày là chừng 12 mét khối mỗi giây, nên đây không phải con suối con. Trời đang ấm, tuyết trên núi tan. Trong bốn ngày đầu, lưu lượng tăng đều từ 1 lên 3. Tại thời điểm $t$, lưu lượng là

$$f(t)=1+\frac t2$$

Nếu một con sông lúc nào cũng chảy 2 triệu một ngày thì sau 3 ngày có 6 triệu trôi qua: chiều cao nhân chiều rộng, tức là diện tích một hình chữ nhật. Con sông của ta thì lúc chảy ít lúc chảy nhiều. Nhưng trong một dải thời gian thật mỏng, lưu lượng gần như không đổi, và tất cả các dải ghép lại thì lấp đầy phần đất dưới đường cong. Vì thế diện tích phần đất ấy chính là lượng nước. Với hai ngày đầu, ta viết $\int_0^2 f(t)\,dt$, đọc là "tích phân của $f$ từ 0 đến 2". Số 0 và số 2 là hai đầu mút, sách giáo khoa gọi là hai **cận** của tích phân: 0 là cận dưới, 2 là cận trên.

![Hình 1. Sổ Nhanh. Độ cao của đường là lưu lượng. Phần đất bên dưới, từ 0 đến 2, là lượng nước của hai ngày đầu.](figs/01-vi.svg)

Ở đây mép trên là đường thẳng nên khỏi cần đến dải mỏng. Lấy chiều rộng của mảnh đất nhân với chiều cao trung bình, mà chiều cao trung bình thì nằm chính giữa chiều cao bên trái và chiều cao bên phải. Vì sao lại chính giữa? Kẻ một đường nằm ngang ở độ cao ấy. Bên phải có một tam giác nhỏ thừa ra phía trên. Bên trái thiếu đúng một tam giác như thế ở phía dưới. Cắt tam giác thừa, xoay lại, nó lấp vừa chỗ thiếu, và mảnh đất thành hình chữ nhật.

| Đến hết ngày | Cao bên trái | Cao bên phải | Cao trung bình | Lượng nước |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1,5 | 1,25 | 1,25 |
| 2 | 1 | 2 | 1,5 | 3 |
| 3 | 1 | 2,5 | 1,75 | 5,25 |
| 4 | 1 | 3 | 2 | 8 |

Bảng mới có hai dòng, Oliver đã chạy trước. Hai ngày được 3 triệu, vậy bốn ngày được 6. Với một con sông chảy đều thì đoán thế là phải. Nhưng mảnh đất của ngày thứ ba và ngày thứ tư cao hơn mảnh của hai ngày đầu, nên chứa 5 triệu chứ không phải 3.

## Cận trên có tên riêng

Trong bảng chẳng có gì buộc cận trên phải rơi vào nửa đêm. Cho cận trên là một thời điểm $x$ bất kỳ trong bốn ngày ấy. Khi đó mảnh đất rộng $x$, bên trái cao 1, bên phải cao $1+\frac x2$, nên chiều cao trung bình là $1+\frac x4$:

$$F(x)=\int_0^x f(t)\,dt=x\Bigl(1+\frac x4\Bigr)=x+\frac{x^2}4$$

Với $x=2$ ta được 3, đúng như trong bảng. Với trưa ngày thứ ba, $x=2{,}5$, ta được $2{,}5+1{,}5625$, tức là 4,0625. Còn $F(0)=0$, vì chưa có lúc nào trôi qua thì cũng chưa có giọt nước nào trôi qua.

Đây chính là thứ ông giữ sổ còn thiếu. Ông cứ đi tìm một con số, trong khi câu hỏi cần một con số cho *mỗi* cận trên. Đó là một **hàm số**. Ta gọi $F$ là **hàm tích phân** của $f$: cho vào một cận trên, nhận về lượng nước tính đến lúc ấy.

Dưới dấu tích phân có hai chữ, mỗi chữ một việc. Chữ $t$ đi từ 0 đến cận trên, và đến đâu cũng cho biết chỗ ấy đất cao bao nhiêu. Chữ $x$ là cận trên, đứng yên trong lúc $t$ đi. Nếu viết $x$ ở cả hai chỗ rồi thay 2 vào, số 2 sẽ rơi vào cả hai chỗ. Khi đó suốt hai ngày đất đều cao 2, và lượng nước thành 4. Kết quả đúng là 3.

![Hình 2. Trang đầu tiên của sổ Nhiều. Các chấm là bốn dòng của bảng. Đường nét đứt là điều Oliver đoán.](figs/02-vi.svg)

::: {.verse}
**Bây giờ là lúc nào?**

| Thư hỏi: đến bây giờ
| Nước qua bao nhiêu rồi?
| Ta đoán trưa thứ hai,
| Thư về: "Sai." Thế thôi.
|
| Đoán thứ ba, thứ tư,
| Tính kỹ đến từng giây,
| Phong bì quay trở lại,
| Chữ "sai" nằm ngay đây.
|
| Thôi, gửi cả đường cong,
| Đủ mọi ngày, mọi giờ.
| Ông viết thư lúc nào,
| Nhìn vào, khỏi phải chờ.
:::

## Hai cuốn sổ, một dòng sông

Sau ngày thứ tư, trời trở lạnh. Lưu lượng giảm đều từ 3 về 1, đến hết ngày thứ tám. Oliver nghĩ: vậy lượng nước cũng sẽ giảm.

Không phải thế. Mỗi ngày nước một ít đi, nhưng vẫn trôi qua theo chiều cũ. Trong ngày thứ năm, lưu lượng giảm từ 3 xuống 2,5, trung bình là 2,75, nên 8 triệu có sẵn được cộng thêm 2,75 triệu. Đến các ngày 5, 6, 7 và 8, lượng nước là 10,75, rồi 13, rồi 14,75, rồi 16. Đường cong của sổ Nhiều vẫn leo lên, chỉ là càng ngày càng thoải.

Đến ngày thứ chín thì có chuyện lạ. Phía dưới kho lưu trữ một quãng, sông của ta đổ vào một con sông lớn hơn, và con sông lớn đang lũ. Nó đẩy nước chảy ngược lên, qua kho lưu trữ, mỗi ngày 1 triệu. Cây bút ghi $-1$. Phần đất nằm dưới trục được tính là khoản nợ, như ở truyện 10.5, và đến hết ngày hôm ấy lượng nước là 15.

![Hình 3. Hai cuốn sổ, cuốn trên cuốn dưới, cho cùng chín ngày. Sổ Nhanh cao nhất ở ngày 4. Sổ Nhiều cao nhất ở ngày 8, lúc nước quay đầu.](figs/03-vi.svg)

| Nếu sổ Nhanh | thì sổ Nhiều |
|---|---|
| ở trên 0 và tăng | leo lên, mỗi lúc một dốc hơn |
| ở trên 0 và giảm | leo lên, mỗi lúc một thoải hơn |
| bằng 0 trong một thời gian | nằm ngang |
| ở dưới 0 | đi xuống |

## Bước nhảy không đến nơi

Đầu ngày thứ chín, nước quay đầu đột ngột đến mức cây bút nhảy một bậc, từ 1 xuống $-1$. Sổ Nhiều có nhảy theo không?

Suốt chín ngày ấy, dù nước chảy xuôi hay ngược, lưu lượng chưa lúc nào quá 3. Vì vậy trong năm phút chỉ có một ít nước trôi qua. Dải ứng với quãng thời gian $h$ không thể lớn hơn hình chữ nhật rộng $h$, cao 3, mà hình chữ nhật ấy chứa $3h$. Giờ thì cá cược được rồi, như ở Chương 5. Bạn đưa ra một sai số, nhỏ bao nhiêu tùy ý. Tôi phải đáp bằng một quãng thời gian đủ ngắn để lượng nước thay đổi chưa đến sai số ấy. Giả sử bạn đưa ra $\frac1{100}$ của một triệu. Tôi đáp: $\frac1{300}$ ngày, vì $3\cdot\frac1{300}=\frac1{100}$. Quãng ấy dài 4,8 phút. Hai cận trên cách nhau chưa đến 4,8 phút thì hai lượng nước chênh nhau chưa đến sai số của bạn. Bạn đưa sai số nhỏ hơn một nghìn lần, tôi lấy quãng thời gian ngắn hơn một nghìn lần. Lần nào tôi cũng đáp được, nên $F$ **liên tục** tại mọi điểm, kể cả ở ngày 8. Sổ Nhanh nhảy bậc, sổ Nhiều chỉ gãy góc.

![Hình 4. Nửa ngày trước và nửa ngày sau ngày 8. Bên trái, sổ Nhanh nhảy bậc. Bên phải, sổ Nhiều gãy góc nhưng không nhảy.](figs/04-vi.svg)

Ta chỉ dùng một điều: có một mức mà lưu lượng không bao giờ vượt qua. Muốn sổ Nhiều nhảy bậc thì phải có một khối nước trôi qua không tốn chút thời gian nào, mà lưu lượng đã có mức chặn thì không làm được việc ấy.

## Tính từ bao giờ?

Vẫn còn một chỗ bỏ ngỏ, và Oliver là người tìm ra. Ở mặt sau tấm thiếp thứ ba, người gác âu có viết một dòng mà chưa ai đọc: *Tôi nhận việc lúc hết ngày thứ hai, và tôi đếm từ lúc ấy.* Trước đó đã có 3 triệu trôi qua mà ông ta không thấy. Vậy với ông ta, con số nào ông giữ sổ gửi đi cũng thừa 3, dù có đoán đúng ngày. Lượng nước của ông ta là $F(x)-3$. Vẫn là đường cong cũ, dời xuống 3. Hết ngày 8, trạm âu có 13 còn kho lưu trữ có 16. Ai bắt đầu vào lúc khác thì được cùng một hình dáng, chỉ nằm ở độ cao khác.

![Hình 5. Một dòng sông, hai lúc bắt đầu. Đường cong của trạm âu là đường cong của kho lưu trữ dời xuống 3.](figs/05-vi.svg)

Thế là ông giữ sổ thôi không ném các con số về phía trạm âu nữa. Ông vẽ đường cong của chín ngày lên một tờ giấy sạch, rồi viết bên dưới: *Thưa ông, ông biết mình viết thư lúc nào, còn chúng tôi thì không. Xin tìm lúc ấy trên trục nằm ngang rồi nhìn lên. Nếu ông đếm từ một ngày muộn hơn, xin trừ đi lượng nước của ngày ấy.* Ông đổi mũ hai lần, mỗi chữ ký một chiếc.

Sáng hôm sau, trạm âu gửi lại một tấm thiếp: *Cảm ơn ông. Thế còn đến bây giờ?*

## Con đường đã đi

![Hình 6. Từ một câu hỏi đến một hàm số. Hàng dưới là ba việc hàm số ấy làm khi sổ Nhanh đổi hay khi lúc bắt đầu đổi.](figs/06-vi.svg)

::: {.verse}
**Hai cuốn sổ**

| Nhanh dương mà lại tăng dần,
| Nhiều leo thêm dốc mỗi lần bước lên.
| Nhanh dương mà bớt, chớ quên
| Nhiều leo thoải lại, vẫn lên từng phần.
| Nhanh bằng không, nước dừng chân,
| Nhiều nằm ngang đó, chẳng cần đi đâu.
| Nhanh âm, nước chảy ngược mau,
| Nhiều thôi leo dốc, quay đầu xuống ngay.
| Nhanh mà nhảy bậc trong ngày,
| Nhiều không nhảy được, chỉ thay dốc liền.
:::

Giáo sư Abel chép hai đường cong lên giấy mỏng rồi áp lên cửa kính, đường nọ chồng lên đường kia. Sổ Nhanh cao nhất ở ngày 4, mà cũng đúng ngày 4 thì sổ Nhiều dốc nhất. Ông hỏi bâng quơ, chẳng riêng ai, rằng đó có phải là tình cờ không.

## Bí mật toán học

> **Hàm tích phân.** Cho $f$ khả tích trên đoạn $[a,b]$. Hàm tích phân của $f$ (tích phân theo cận trên thay đổi) là $\displaystyle F(x)=\int_a^x f(t)\,dt$ với $a\le x\le b$. Nói riêng, $F(a)=0$.
>
> **Hàm tích phân liên tục.** Nếu $|f(t)|\le B$ với mọi $t$ thuộc $[a,b]$ thì $|F(y)-F(x)|\le B\,|y-x|$ với mọi $x$ và $y$ thuộc $[a,b]$.
>
> **Bắt đầu ở chỗ khác.** Với mọi $c$ thuộc $[a,b]$, ta có $\displaystyle\int_c^x f(t)\,dt=F(x)-F(c)$.

Cách đọc các ký hiệu: **khả tích** nghĩa là các dải nằm lọt bên trong và các dải trùm ra bên ngoài cùng ép về một số, như ván và vải ở Chương 10. Ký hiệu $[a,b]$ là đoạn gồm mọi số từ $a$ đến $b$, kể cả hai đầu. Chữ $B$ là một mức chặn cho độ lớn của $f$, trong truyện mức ấy là 3. Hai vạch đứng là giá trị tuyệt đối.

Vì sao điều này đúng: các mảnh đất cộng lại được với nhau. Với $x<y$, mảnh từ $a$ đến $y$ gồm mảnh từ $a$ đến $x$ và mảnh từ $x$ đến $y$. Do đó $F(y)-F(x)=\int_x^y f$. Mảnh này rộng $y-x$, chiều cao nằm giữa $-B$ và $B$, nên diện tích nằm giữa $-B(y-x)$ và $B(y-x)$. Trong cuộc cá cược, nếu $B$ khác 0 thì với sai số $\varepsilon$ ta đáp bằng quãng thời gian $\varepsilon/B$. Chữ $\varepsilon$, đọc là "épsilon", là ký hiệu quen dùng cho sai số. Quãng ấy dùng được ở mọi chỗ. Truyện 6.4 gọi điều đó là liên tục đều.

Hàm số khả tích thì phải bị chặn, vì có bị chặn mới đặt được ván và phủ được vải. Nhưng bị chặn thì chưa chắc đã khả tích. Hàm số bằng 1 tại mọi phân số và bằng 0 tại mọi số khác không có tích phân, như truyện 10.8 cho thấy, nên cũng không có hàm tích phân.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm tích phân | Bức thư quên đề ngày, và đường cong có đủ mọi lúc | Trả lời "đến $x$ được bao nhiêu" cho mọi $x$ một lượt |
| Hai chữ khác nhau | Người đi đường $t$, và cận trên $x$ đứng yên | Đọc $\int_a^x f(t)\,dt$ mà không lẫn |
| Sổ Nhanh trên 0 thì sổ Nhiều leo lên | Bốn ngày lạnh, lượng nước vẫn tăng | Không lẫn "chậm lại" với "đi lùi" |
| Dưới 0 là khoản nợ | Con sông bị đẩy ngược | Thấy lượng nước lớn nhất ở đâu |
| Không nhảy bậc | Trong 4,8 phút, nhiều nhất một phần trăm triệu | Biết hàm tích phân luôn liên tục |
| Bắt đầu ở chỗ khác | Đường cong của trạm âu thấp hơn 3 | So hai cuốn sổ mở vào hai lúc khác nhau |

## Thử nghĩ xem

1. Một vòi nước chảy 2 lít mỗi phút trong 3 phút. Sau đó khóa vòi 2 phút. Rồi có người múc ra 1 lít mỗi phút trong 2 phút. Hãy tả đường cong của sổ Nhiều. Đường ấy nằm ngang ở đâu, gãy góc ở đâu?
2. Trong truyện, vào những thời điểm nào thì vừa đúng 15 triệu đã trôi qua? Muốn một lượng nước xuất hiện hai lần thì lưu lượng phải thế nào?
3. Cho $f$ bằng $-1$ khi $t<0$ và bằng $1$ khi $t\ge0$, bắt đầu tính từ $-1$. Hãy chỉ ra rằng $F(x)=|x|-1$ với $x$ từ $-1$ đến $1$. Bước nhảy đã biến thành gì?

::: {.answers}
**Lời giải.** 1. Đường cong đi thẳng từ 0 lên 6, nằm ở mức 6 từ phút 3 đến phút 5, rồi đi thẳng xuống 4 ở phút 7. Hai chỗ gãy góc là phút 3 và phút 5, nơi lưu lượng nhảy bậc. 2. Lần thứ nhất trên đường leo lên, trong ngày thứ tám: $8+3s-\frac{s^2}4=15$ với $s\approx3{,}17$ ngày kể từ ngày 4, nên $x\approx7{,}17$. Lần thứ hai là cuối ngày 9. Giữa hai thời điểm có cùng lượng nước, lưu lượng không thể lúc nào cũng dương. Phải có lúc nó âm, hoặc nó bằng 0 suốt quãng ấy. 3. Với $x\le0$, mảnh đất rộng $x+1$ và có chiều cao $-1$, nên $F(x)=-x-1$. Tại $0$ giá trị là $-1$. Từ đó trở đi được cộng thêm $x$, nên $F(x)=x-1$. Gộp cả hai lại là $|x|-1$. Bước nhảy đã thành chỗ gãy góc tại $0$.
:::

## Ghi chú lịch sử

**Chiều cao trung bình của một tốc độ.** Nicole Oresme sống ở thế kỷ 14. Ông đã vẽ một đại lượng thay đổi theo một đại lượng khác, từ rất lâu trước Descartes, và ông chứng minh một quy tắc về những vật có tốc độ tăng đều. Một vật như thế đi được đúng bằng quãng đường của một vật suốt thời gian ấy chỉ giữ một tốc độ, là tốc độ ở chính giữa quãng thời gian. Cái bảng trong truyện cũng dùng quy tắc này: khi lưu lượng tăng đều, lượng nước bằng thời gian nhân với lưu lượng ở chính giữa.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Nicole Oresme", MacTutor History of Mathematics, Đại học St Andrews.*

**Chữ S dài có hai đầu.** Ngày 29 tháng 10 năm 1675, Gottfried Wilhelm Leibniz viết rằng nên dùng $\int$ thay cho "omn.", là chữ viết tắt của một từ Latinh có nghĩa là "tất cả". Dấu ấy là một chữ S kéo dài, lấy từ "summa", nghĩa là tổng. Hai cận thì mãi về sau mới có. Lúc đầu người ta chỉ nói chúng bằng lời. Leonhard Euler viết chúng trong ngoặc bên cạnh dấu tích phân. Còn hai chữ nhỏ ở dưới và ở trên, như trong $\int_a^b$, là của Joseph Fourier, ông dùng chúng trong cuốn sách về nhiệt năm 1822.

*Nguồn: "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics, Đại học St Andrews.*
