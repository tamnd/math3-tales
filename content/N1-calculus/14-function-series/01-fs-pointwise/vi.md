---
title: Những mô hình trơn và vách đá
form: 2
quote: "Vách đá thì không đổ khuôn được. Tôi đổ bốn cái rồi, giờ vẫn còn đang quét."
by: "Bác Vessolm, thợ làm mô hình, tay cầm chổi"
---

Bác Vessolm là một phụ nữ làm nghề đắp mô hình, lúc nào cũng mặc hai chiếc tạp dề chồng lên nhau, để thạch cao dính ở chiếc ngoài khỏi làm bẩn thạch cao dính ở chiếc trong. Trong sân nhà bác, những tấm ván dài gác trên giá gỗ, và trên mỗi tấm ván là một thung lũng. Mẫu mới nhất do một trường học đặt: dài một mét, đáy phẳng, tận cùng bên phải là một vách đá cao một mét.

Thạch cao ướt không chịu đứng thành vách. Đổ lên là sụp xuống, phủ kín cả giày. Vì thế bác Vessolm bắt đầu bằng thứ dễ hơn: một con dốc thoải đều, đầu bên trái cao 0, đầu bên phải cao 1 mét. Rồi tối nào bác cũng cầm dao nạo đi dọc tấm ván, làm theo đúng một quy tắc: *chỗ mang số nào thì giữ lại đúng bấy nhiêu phần của độ cao đang có*. Ở chỗ cách đầu trái 0,5 mét, bác giữ lại một nửa. Ở chỗ 0,9 mét, bác giữ lại chín phần mười. Còn ở mép cuối, chỗ 1 mét, bác giữ lại tất cả.

Ngày 1, độ cao tại chỗ $x$ là $x$. Ngày 2 là $x\cdot x$, ngày 3 là $x^3$, và ngày $n$ là $x^n$. Cả vị trí lẫn độ cao đều tính bằng mét.

![Hình 1. Mô hình trong bốn ngày khác nhau. Đường nào cũng bắt đầu ở độ cao 0 và kết thúc ở độ cao 1.](figs/01-vi.svg)

Cô bé Alice miết ngón tay dọc từng mô hình. Không gặp cạnh sắc nào, cũng không vấp chỗ nào. Cậu Oliver thấy thế thì lo cho nhà trường. "Cái nào cũng trơn cả," cậu nói, "vậy cái cuối cùng cũng sẽ trơn thôi."

Nghe rất phải. Điều gì đúng với mọi mô hình thì hẳn đúng với mô hình cuối cùng. Chỉ có điều, không có mô hình cuối cùng nào hết. Ngày mai bác Vessolm lại nạo, ngày kia cũng vậy, và con dao chẳng bao giờ được cất đi. Muốn nói đến mô hình *hoàn thành*, trước hết ta phải nói rõ đó là cái gì.

## Một cái ghim, một chỗ

Alice cắm một cái ghim xuống ván ở chỗ 0,9 mét. Phần còn lại của thung lũng, cô không nhìn đến. Ở chỗ cái ghim, mỗi tối chỉ có một con số, là độ cao tại đó: 0,9, rồi 0,81, rồi khoảng 0,73, và tiếp nữa. Đó là một dãy số, và từ Chương 2 ta đã biết thế nào là giới hạn của một dãy số. Cô cắm thêm ba cái ghim nữa.

| Ngày | Độ cao tại 0,5 | tại 0,9 | tại 0,99 | tại 1 |
|---:|---:|---:|---:|---:|
| 1 | 0,500 | 0,900 | 0,990 | 1,000 |
| 5 | 0,031 | 0,590 | 0,951 | 1,000 |
| 20 | 0,000 | 0,122 | 0,818 | 1,000 |
| 100 | 0,000 | 0,000 | 0,366 | 1,000 |
| 500 | 0,000 | 0,000 | 0,007 | 1,000 |

Các số đã làm tròn. Chỗ ghi 0,000 thật ra vẫn còn một lớp thạch cao rất mỏng. Tại ba cái ghim đầu, độ cao hình như đi về 0. Bảng số chỉ cho ta ngờ như vậy, nên ta tìm lý do.

Hãy đứng ở chỗ 0,9. Sau bảy tối, độ cao còn khoảng 0,48, tức là chưa đến một nửa. Bảy tối sau lại làm đúng như thế với phần còn lại, và chỉ còn chưa đến một nửa của một nửa. Sau 70 tối, độ cao đã bị chia đôi hơn mười lần, nên còn chưa đến một phần nghìn mét. Bạn nêu một độ cao nhỏ bao nhiêu cũng được: chia đôi đủ nhiều lần là xuống thấp hơn.

Tại 0,99, muốn giảm một nửa phải chờ rất lâu, mất 69 tối, nhưng rồi cũng tới. Có phải chỗ nào trước mép cuối cũng tới được không? Gọi $x$ là một chỗ như thế. Độ cao ở đó chỉ giảm, mà không bao giờ xuống dưới 0, nên có một giới hạn $L$ (Chương 3). Thêm một tối là mọi độ cao tại chỗ này đều nhân với $x$. Khi ấy giới hạn cũng nhân với $x$ (Chương 2), tức là thành $xL$. Nhưng dãy số vẫn là dãy ấy, chỉ tính muộn đi một ngày, nên giới hạn vẫn là $L$. Vậy $xL=L$. Vì $x$ nhỏ hơn 1, điều đó chỉ xảy ra khi $L=0$. Vậy bạn đòi thấp đến đâu, chỗ nào trước mép cuối rồi cũng xuống tới đó.

![Hình 2. Ba cái ghim, mỗi cái có dãy độ cao của riêng mình. Ghim ở 0,99 cần lâu hơn hẳn ghim ở 0,9.](figs/02-vi.svg)

Bây giờ ta nói được mô hình hoàn thành là gì. Bạn đến một chỗ, đứng đó chờ, xem dãy độ cao ở đấy ổn định về số nào, rồi ghi số ấy lại. Sau đó bạn sang chỗ khác. Nếu chỗ nào cũng làm được như vậy, ta nói các mô hình **hội tụ điểm**, nghĩa là hội tụ tại từng điểm một, và hàm số gồm tất cả các giới hạn ấy là **giới hạn điểm**. Hàm số này không nằm trên tấm ván nào. Đó là một bản vẽ, trong đó mỗi chỗ có độ cao của mình.

## Bản vẽ bị rách

Với đơn đặt hàng của nhà trường, bản vẽ trông thế này. Mọi chỗ trước mép cuối có độ cao 0, riêng mép cuối có độ cao 1. Vậy trong thung lũng hoàn thành *có* vách đá, cao một mét, dù chẳng mô hình nào có vách.

![Hình 3. Bản vẽ của mô hình hoàn thành. Vòng tròn rỗng cho biết đáy phẳng kéo đến sát mép cuối nhưng không gồm mép ấy. Riêng mép cuối đứng một mình ở độ cao 1.](figs/03-vi.svg)

Vách đá lọt vào bằng lối nào? Hãy cắm ghim mỗi lúc một gần mép cuối, tại 0,9999, rồi 0,99999, và đọc bảng theo hai cách. Đi sang phải *dọc một hàng*: ngày giữ nguyên, còn vị trí tiến ra mép. Mô hình của ngày hôm ấy không có bước nhảy, nên độ cao tiến đến 1. Đi *dọc một cột* từ trên xuống: vị trí giữ nguyên, còn ngày tháng trôi qua. Độ cao tiến về 0.

| Ngày | tại 0,9 | tại 0,99 | tại 0,9999 | cả hàng tiến đến |
|---|---:|---:|---:|---:|
| 1 | 0,900 | 0,990 | 1,000 | 1 |
| 20 | 0,122 | 0,818 | 0,998 | 1 |
| 100 | 0,000 | 0,366 | 0,990 | 1 |
| cả cột tiến về | 0 | 0 | 0 | ? |

![Hình 4. Hai lối đi vào góc bảng. Đi dọc hàng thì đến 1, đi dọc cột thì đến 0.](figs/04-vi.svg)

Ở góc bảng có dấu hỏi, hai câu trả lời gặp nhau. Cho vị trí chạy đến mép trước, rồi mới cho ngày trôi: được 1. Cho ngày trôi trước, rồi mới cho vị trí chạy đến mép: được 0. Viết bằng ký hiệu, giới hạn trong ngoặc được lấy trước:

$$\begin{gathered}\lim_{n\to\infty}\Big(\lim_{x\to1}x^n\Big)=1,\\ \lim_{x\to1}\Big(\lim_{n\to\infty}x^n\Big)=0\quad(x<1).\end{gathered}$$

Vậy cho cái nào chạy trước là chuyện có khác. Không có bước nhảy là nói về lối đi dọc hàng, còn mô hình hoàn thành lại làm theo lối đi dọc cột. Hai lối ấy không nhất thiết dẫn đến cùng một số.

::: {.verse}
**Con dao nạo**

| Con dao mỗi tối đi ngang,
| Giữa đường để nửa, cuối hàng để nguyên.
| Hôm sau lại nạo khắp triền,
| Dốc cong một nét nối liền gần xa.
| Ngón tay miết thử đi qua,
| Chẳng đâu có bậc, chẳng va bao giờ.
| Thế mà bản vẽ, ai ngờ,
| Cuối hàng vách đứng trơ trơ một mình.
:::

## Vách đá có đỉnh

Nhà trường chưa bằng lòng. Đỉnh vách đá này chỉ là một điểm, không con dê nào đứng nổi. Bác Vessolm bèn lấy tấm ván hai mét, định dựng vách ở chính giữa.

Nếu cứ theo quy tắc cũ thì hỏng việc. Ở chỗ 1,1 mét, mỗi tối quy tắc ấy làm độ cao *tăng* thêm một phần mười, và sau tám tối đã hơn gấp đôi. Dãy số ở cái ghim này không có giới hạn, nên tại đó không hề có mô hình hoàn thành. Giới hạn điểm có tồn tại hay không, còn tùy ta hỏi những chỗ nào.

Bác bèn dùng một phân số. Ngày $n$, mô hình mới có độ cao

$$\frac{x^n}{1+x^n}$$

tại chỗ $x$, với $x$ từ 0 đến 2 mét. Trước mét thứ nhất, $x^n$ tiến về 0, nên phân số cũng tiến về 0. Tại 1, ngày nào phân số cũng bằng $\frac12$. Còn sau chỗ 1 mét? Ta chia cả tử lẫn mẫu cho $x^n$, được $1/(1+\frac1{x^n})$. Lúc này $\frac1x$ nhỏ hơn 1, nên các lũy thừa của số ấy tiến về 0 như ta vừa thấy, và phân số tiến đến 1.

![Hình 5. Tấm ván dài. Các mô hình dốc dần lên ở giữa. Trong bản vẽ, đáy cao 0, đỉnh cao 1, và có một điểm đứng lưng chừng.](figs/05-vi.svg)

Sau 100 ngày, độ cao tại 0,9 mét chưa đến một phần mười milimét, còn tại 1,1 mét là khoảng 0,9999 mét. Một con dê thạch cao đứng vậy là vững rồi. Nhà trường nhận mô hình của ngày 100, và mô hình ấy không có bước nhảy nào. Bản vẽ thì có một.

## Cái gì qua được đến giới hạn?

Như thế, mô hình hoàn thành không thừa hưởng hết những gì các mô hình có. Vậy điều gì thì chắc chắn còn? Giới hạn được lấy riêng tại từng chỗ, từ những con số. Cho nên điều gì chỉ cần kiểm tra ở một hay hai chỗ, với các chữ "ít nhất" hoặc "nhiều nhất", thì còn giữ được, vì giới hạn của các số giữ được những điều ấy.

| Mọi mô hình đều có | Giới hạn có không? | Vì sao |
|---|---|---|
| Không độ cao nào dưới 0 | Có | Các số ít nhất bằng 0 thì giới hạn ít nhất bằng 0 |
| Đi sang phải không bao giờ xuống dốc | Có | Mỗi ngày so sánh hai chỗ, rồi lấy giới hạn |
| Tại 0,9, độ cao *lớn hơn* 0 | Chưa chắc | "Lớn hơn" có thể thành "bằng" |
| Không có bước nhảy | Chưa chắc | Muốn thấy bước nhảy, phải so một chỗ với mọi chỗ ở gần, chứ không chỉ với một hai chỗ |

Mô hình hoàn thành còn có cân nặng và độ dốc. Hai thứ này có qua được không, Truyện 14.4 sẽ đem cân ra hỏi.

::: {.verse}
**Lời cái ghim**

| Tôi chỉ canh một chỗ,
| Ngày nối ngày trôi qua.
| Cao bao nhiêu, tôi rõ,
| Đừng hỏi tôi chuyện xa.
:::

## Con đường đã đi

![Hình 6. Mỗi chỗ đi đường riêng đến giới hạn của mình. Có điều qua được, có điều có thể mất.](figs/06-vi.svg)

Tối ngày 100, Oliver ngồi tính bên tấm ván một mét đã nạo. Tại mỗi cái ghim, từ ngày nào thì độ cao chưa đến một phần mười mét? Tại 0,5 là ngày 4, tại 0,9 là ngày 22, còn tại 0,99 phải đợi đến ngày 230. Mỗi chỗ một câu trả lời. Nhưng bác thợ sơn chỉ đến một lần, trong một ngày, và sơn luôn cả thung lũng. Liệu có *một* ngày mà từ đó trở đi, ở mọi chỗ, mô hình đều gần với bản vẽ không?

## Bí mật toán học

> **Hội tụ điểm.** Các hàm số $f_1,f_2,f_3,\ldots$ trên tập xác định $D$ hội tụ điểm đến $f$ nếu $\lim_{n\to\infty}f_n(x)=f(x)$ với mỗi $x$ thuộc $D$.
>
> **Nói bằng ngày $N$.** Với mỗi $x$ thuộc $D$ và mỗi $\varepsilon>0$, có một $N$ sao cho $|f_n(x)-f(x)|<\varepsilon$ với mọi $n\ge N$. Số $N$ được phép phụ thuộc vào $\varepsilon$ *và vào* $x$.
>
> **Điều giữ được.** Nếu $f_n\ge0$ với mọi $n$ thì $f\ge0$. Nếu mọi $f_n$ đều tăng thì $f$ không giảm: từ $x<y$ suy ra $f(x)\le f(y)$.
>
> **Điều có thể mất.** Mọi $f_n$ liên tục mà $f$ vẫn có thể không liên tục. Trên $[0;1]$, các hàm số $x^n$ hội tụ điểm đến hàm số bằng $0$ khi $x<1$ và bằng $1$ khi $x=1$.

Hãy đọc $f_n(x)$ là "độ cao ngày $n$ tại chỗ $x$". Tập $D$ gồm những chỗ được hỏi, chẳng hạn tấm ván từ 0 đến 1. Chữ $\varepsilon$ (epsilon) cho biết độ cao phải gần đến mức nào, còn $N$ là ngày mà từ đó trở đi độ cao đủ gần như thế. Trong ô thứ hai, vị trí được nêu *trước* ngày. Người chọn ngày đã biết chỗ ấy ở đâu, nên chỗ nào chậm thì được phép hẹn ngày muộn.

## Sổ tay của Alice

| Ý | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Giới hạn điểm | Một cái ghim ở một chỗ, và một dãy độ cao | Nói được mô hình hoàn thành là gì, dù không có ngày cuối cùng |
| Hai giới hạn theo hai thứ tự | Góc bảng có hai câu trả lời | Tìm ra chỗ bước nhảy lọt vào |
| Còn tùy hỏi ở đâu | Tại 1,1 mét, độ cao cứ tăng mãi | Trước hết hỏi: hội tụ trên tập nào? |
| "Ít nhất" thì giữ được, "lớn hơn" thì chưa chắc | Lớp thạch cao mỏng dần rồi hết | Biết điều gì được đem sang giới hạn |
| Tính liên tục có thể mất | Mép cuối đứng một mình ở độ cao 1 | Đừng tin một giới hạn chỉ vì các mô hình đều trơn |

## Thử nghĩ xem

1. Ngày $n$, một mô hình dài một mét có độ cao $x/n$ tại chỗ $x$. Bản vẽ của mô hình hoàn thành ra sao, và có bước nhảy không?
2. Nếu hỏi các mô hình đã nạo $x^n$ ở cả chỗ $x=-1$ thì sao? Bản vẽ có độ cao nào tại đó không?
3. Trong một loạt mô hình, tại chỗ 0,3 mô hình nào cũng thấp hơn 2 mét. Oliver bảo: "Vậy tại đó mô hình hoàn thành cũng thấp hơn 2 mét." Cậu nói có đúng không?

::: {.answers}
**Lời giải.** 1. Tại mỗi chỗ, $x/n$ tiến về 0, nên bản vẽ phẳng lì, chỗ nào cũng cao 0, và không có bước nhảy. Tính liên tục có thể mất, nhưng không nhất thiết phải mất. 2. Các độ cao sẽ là $-1,1,-1,1$ và cứ đổi dấu như vậy. Dãy số này không ổn định, nên tại $-1$ bản vẽ không có độ cao nào. 3. Chưa đúng hẳn. Trong bản vẽ, độ cao tại đó *nhiều nhất* là 2 mét. Các độ cao có thể là 1,9, rồi 1,99, rồi 1,999, và khi ấy giới hạn đúng bằng 2 mét.
:::

## Ghi chú lịch sử

**Một định lý có ngoại lệ.** Trong giáo trình năm 1821, Augustin-Louis Cauchy khẳng định rằng một chuỗi hội tụ gồm các hàm số liên tục thì có tổng liên tục. Chuỗi là một tổng không có số hạng cuối, và tổng của những số hạng đầu đóng vai các mô hình của chúng ta. Đọc theo nghĩa của các từ ngày nay thì câu ấy sai, và vách đá của chúng ta cho thấy vì sao. Năm 1826, Niels Henrik Abel viết rằng định lý này "có những ngoại lệ". Cauchy im lặng rất lâu. Đến năm 1853, ông đưa ra một phát biểu đã sửa, đòi mọi tổng của những số hạng về sau phải "luôn luôn" trở nên nhỏ, và giải thích vì sao một ví dụ giống ví dụ của Abel không trái với phát biểu ấy. Ông không nhắc tên Abel. Năm 1821 Cauchy thật sự muốn nói gì, các nhà sử học vẫn còn tranh luận.

*Nguồn: M. G. Katz, "A two-track tour of Cauchy's Cours", arXiv 2107.00207, mục 6.*
