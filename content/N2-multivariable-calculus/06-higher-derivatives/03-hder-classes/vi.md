---
title: Nhẵn đến mức nào là nhẵn?
form: 2
quote: "Tôi chỉ khai những gì tôi thấy. Phần còn lại ở trên quần của ông."
by: "Bát canh ra làm chứng"
---

Đường xe trượt của Oliver làm xong hôm thứ Ba, và hôm thứ Ba thì còn hoàn hảo. Đường từ phía tây đổ xuống, chạy ngang một quãng, rồi leo lên một con dốc nhỏ để xe chậm dần và dừng lại. Dốc ấy cậu đắp theo công thức. Tính từ chỗ nối, nơi quãng nằm ngang kết thúc và dốc bắt đầu, cứ đi thêm $x$ mét thì mặt tuyết cao hơn quãng nằm ngang $\frac{x^2}{4}$ mét. Ngay tại chỗ nối, công thức cho 0, nên không có bậc nào. Cách đó mười xentimét, mặt tuyết mới cao lên hai milimét rưỡi, và cả làng chẳng ai nhìn ra chỗ nối ở đâu.

Thứ Tư, bác canh tuyết đến chấm điểm. Mỗi đường xe trượt trên núi của bác có một lá cờ, trên cờ bác sơn một con số cho biết đường tốt đến mức nào. Oliver đã chừa sẵn trên cờ của mình một chỗ cho con số thật to.

Bác tháo găng, lấy tay vuốt qua chỗ nối. Không thấy gì. Bác đặt một tấm ván trượt lên tuyết rồi từ từ đẩy qua. Cũng không thấy gì. "Thế là được số 1," bác bảo. "Muốn có số 2 thì phải hỏi bát canh." Giáo sư Abel đằng nào cũng đang muốn đọc sách, nên ông ngồi lên xe, một tay cầm sách, một tay bưng bát canh đầy. Xe lao xuống dốc, qua quãng nằm ngang mà ông vẫn chưa ngẩng đầu lên, rồi tới chỗ nối. Đúng lúc ấy canh rời khỏi bát.

![Hình 1. Đoạn cuối đường xe trượt của Oliver nhìn từ bên cạnh, chiều dài và chiều cao cùng một tỉ lệ. Xe đi từ bên trái sang. Vòng tròn nhỏ là chỗ nối.](figs/01-vi.svg)

"Tại bát đầy quá," Oliver nói. Alice chỉ múc nửa bát, và giáo sư đi lại một lượt. Bây giờ thì cả hai ống quần của ông đều ướt.

## Bàn tay, ván trượt và bát canh biết được gì

Bát canh biết điều gì về lớp tuyết này mà bàn tay không biết? Ba giám khảo, mỗi người nhận ra một thứ. Bàn tay nhận ra độ cao: gặp bậc là tay vướng lại. Ván trượt nằm áp trên tuyết nên nhận ra độ dốc: nếu độ dốc đột ngột đổi sang số khác thì ở đó có gờ, và ván kêu cạch một tiếng.

Bát canh nhận ra độ cong, tức là độ dốc của độ dốc. Trên quãng nằm ngang, tuyết chỉ phải đỡ chiếc xe. Ở nơi mặt đất cong lên, tuyết còn phải đẩy xe ra khỏi đường thẳng, và chỗ nào cong nhiều thì tuyết đẩy mạnh. Đó là một định luật của cơ học, ở đây ta tạm tin. Lực đẩy tăng lên từ từ thì bát canh không sao. Nhưng nếu cả lực ấy ập đến cùng một lúc, canh sẽ nảy lên.

Dốc của Oliver có độ dốc $\frac{x}{2}$ và độ cong $\frac12$, và độ cong ấy có ngay từ milimét đầu tiên. Trước chỗ nối, độ cong là 0. Tại chỗ nối, nó nhảy.

![Hình 2. Bốn con dốc nối tiếp cùng một quãng nằm ngang. Màu cam chỉ thứ nhảy tại chỗ nối.](figs/02-vi.svg)

Muốn xem từng giám khảo làm việc, Alice viết ra bốn con dốc. Mỗi dốc là độ dốc của dốc đứng sau: độ dốc của $\frac{x^3}{12}$ là $\frac{x^2}{4}$, độ dốc của dốc này là $\frac x2$, và độ dốc của dốc $\frac x2$ là $\frac12$. Trên quãng nằm ngang, độ cao, độ dốc và độ cong đều bằng 0. Bảng dưới đây cho biết chúng bằng bao nhiêu ngay sau chỗ nối.

| Con dốc | Độ cao | Độ dốc | Độ cong | Ai kêu? |
|---|---:|---:|---:|---|
| $\frac12$ | $\frac12$ | 0 | 0 | bàn tay, vì có bậc |
| $\frac{x}{2}$ | 0 | $\frac12$ | 0 | ván trượt, vì có gờ |
| $\frac{x^2}{4}$ | 0 | 0 | $\frac12$ | bát canh |
| $\frac{x^3}{12}$ | 0 | 0 | 0 | không ai trong ba |

Cứ xuống một hàng, bước nhảy $\frac12$ lại lùi sang phải một cột. Ở hàng cuối, bước nhảy ấy vẫn chưa mất. Độ cong của dốc này là $\frac x2$, bắt đầu từ 0, nhưng độ dốc của độ cong thì bắt đầu ngay từ $\frac12$. Ai có dụng cụ nhạy hơn bát canh vẫn chê được. Và nếu người ấy hài lòng với dốc kế tiếp thì một dụng cụ nhạy hơn nữa lại chê dốc kế tiếp đó.

![Hình 3. Độ cao, độ dốc và độ cong của dốc Oliver đắp, bên trái, và của dốc cuối cùng, bên phải. Chỉ nhìn hàng trên thì mắt khó phân biệt được hai chỗ nối.](figs/03-vi.svg)

## Con số trên lá cờ

Ở trường người ta cũng dùng những con số trên cờ ấy, chỉ thêm chữ C đứng trước. C là chữ đầu của từ "continuous", nghĩa là **liên tục**, không nhảy. Đường chỉ qua được bàn tay thì thuộc lớp $C^0$: độ cao không nhảy. Trong $C^1$, độ dốc cũng không nhảy. Trong $C^2$, đến độ cong cũng không nhảy. Nói chung, một hàm số thuộc **lớp $C^k$** nếu mọi đạo hàm của hàm số ấy đến cấp $k$ đều tồn tại ở khắp nơi và không đạo hàm nào nhảy.

Trên sườn núi có hai hướng nên phải xem xét nhiều hơn. Muốn được số 1 thì cả độ dốc về đông lẫn độ dốc về bắc đều không được nhảy. Muốn được số 2 thì xét đủ bốn số bé trên cột biển của bác canh tuyết: hai độ cong $f_{xx}$, $f_{yy}$ và hai đạo hàm hỗn hợp.

Đã được số lớn thì cũng được mọi số nhỏ hơn, vì muốn xét số 2 phải qua bước xét số 0 và số 1 trước. Chiều ngược lại thì không đúng, và bốn con dốc của Alice cho thấy điều đó: mỗi dốc dừng lại ở một lớp khác nhau.

![Hình 4. Lớp này nằm trong lớp kia. Trong mỗi vòng có ghi một hàm số không vào sâu hơn được.](figs/04-vi.svg)

Trong hình có một vòng không mang số. Đó là vòng của những hàm số mà ở chỗ nào cũng đặt khít được một tấm ván phẳng, như ở Chương 4. Hàm số thuộc $C^1$ thì luôn đặt được ván, và đặt được ván thì không có bậc. Nhưng vòng ấy còn có những hàm số không thuộc $C^1$. Nghe thật vô lý: đặt khít được tấm ván tức là đã có độ dốc, còn đòi hỏi gì hơn nữa?

## Con đường chỗ nào cũng có độ dốc

Còn đòi được một điều: từ chỗ này sang chỗ kề bên, độ dốc không nhảy. Lấy con đường có độ cao $x^2\sin\frac1x$, riêng tại $x=0$ thì độ cao là 0. Sin luôn nằm giữa $-1$ và $1$, nên độ cao nằm giữa $-x^2$ và $x^2$. Đi từ 0 đến $x$, ta lên nhiều nhất là $x^2$. Chia cho bước đi, ta được nhiều nhất là $x$, mà $x$ thì tiến về 0. Vậy tại chỗ 0, con đường có độ dốc 0. Ở mọi chỗ khác, quy tắc đạo hàm của tích và của hàm hợp cho độ dốc là

$$2x\sin\frac1x-\cos\frac1x.$$

Gần 0, phần đầu rất bé. Phần sau là cosin của một số khổng lồ. Trên đường về 0, phần này chạy qua chạy lại giữa $-1$ và $1$ nhiều vô hạn lần.

![Hình 5. Con đường run rẩy và độ dốc của con đường ấy. Con đường nằm giữa hai parabol. Độ dốc tại chỗ 0 bằng 0, nhưng dù đến gần chỗ 0 bao nhiêu, ta vẫn gặp lại −1 và 1.](figs/05-vi.svg)

Vậy là chỗ nào cũng có độ dốc mà độ dốc vẫn nhảy. Mặt đất đã đánh lừa chiếc bàn ở mục 6.2 cũng thế, chỉ cao hơn một cấp. Mặt đất ấy có độ cao $xy\frac{x^2-y^2}{x^2+y^2}$, và tại tâm, hai đạo hàm hỗn hợp là $-1$ và $1$. Đi theo cùng một hướng mà ra xa tâm gấp đôi thì độ cao lớn gấp bốn. Mức lên gấp bốn chia cho bước đi gấp đôi thì độ dốc gấp đôi. Độ dốc đổi gấp đôi chia cho bước đi gấp đôi thì độ cong và đạo hàm hỗn hợp giữ nguyên như cũ. Cách tâm một dây, mọi độ dốc đều nằm giữa $-1{,}25$ và $1{,}25$, số này đã có người tính sẵn. Cách nửa dây thì chúng còn một nửa, rồi lại một nửa, cho đến 0. Vậy độ dốc không nhảy, và mặt đất được số 1. Còn đạo hàm hỗn hợp thì giữ nguyên một con số dọc theo mỗi đường thẳng đi từ tâm ra, mà mỗi đường lại một số khác. Tất cả những đường ấy gặp nhau ở một điểm.

![Hình 6. Đạo hàm hỗn hợp của mặt đất kỳ lạ, nhìn từ trên xuống. Mỗi hướng có một con số riêng và giữ con số ấy cho tới tận tâm.](figs/06-vi.svg)

Đó chính là thứ Alice nhìn mãi không ra. Bước nhảy nấp trong các đạo hàm cấp hai, còn mắt ta chỉ quen nhận ra bậc và gờ.

## Ai được mọi con số

Có đường nào mà không dụng cụ nào chê nổi không? Muốn thế thì đạo hàm ở mọi cấp đều phải tồn tại và không nhảy. Hàm số như vậy gọi là **hàm trơn**, và lớp của chúng là $C^\infty$. Ở nhà, trơn là thứ làm ta trượt ngã. Trong toán học, chữ ấy chẳng liên quan gì đến trượt ngã, cũng không có nghĩa là bằng phẳng hay thoai thoải. Mặt biển nổi sóng vẫn có thể trơn, còn con dốc mịn màng của Oliver thì không.

Đa thức là hàm trơn, vì đạo hàm của đa thức lại là đa thức, mà đa thức thì không nhảy. Hàm số $e^x\cos y$ cũng trơn: lấy đạo hàm theo biến nào đi nữa, ta cũng chỉ gặp $e^x\cos y$ hoặc $e^x\sin y$, với dấu cộng hoặc dấu trừ.

Không cần xét lại từng công thức từ đầu. Tổng của hai hàm số thuộc lớp $C^k$ vẫn thuộc $C^k$, vì hai thứ không nhảy cộng lại cũng không nhảy. Theo quy tắc đạo hàm của tích và của hàm hợp, đạo hàm của tích và của hàm hợp chỉ gồm tổng và tích của những đạo hàm không nhảy, nên chúng cũng ở lại trong lớp. Thương của hai hàm số ở lại trong lớp chừng nào mẫu số khác 0, căn bậc hai thì chừng nào số dưới căn còn dương.

Cái phễu $\sqrt{x^2+y^2}$ cho thấy vì sao phải để ý những chỗ ấy. Độ cao của phễu là khoảng cách đến tâm, và tại tâm thì số dưới căn bằng 0. Đi từ tây sang đông qua tâm, độ dốc là $-1$ trước tâm và $1$ sau tâm, một cái gờ không thể rõ hơn. Ở mọi chỗ khác, phễu đều trơn.

![Hình 7. Phễu cắt dọc, và cũng chỗ ấy nhìn từ trên xuống. Bên ngoài hàng rào, đạo hàm nào cũng có.](figs/07-vi.svg)

Bác canh tuyết không lấp những cái hố như thế. Bác dựng một hàng rào quanh hố, rồi ghi lên cờ con số ấy đúng cho mảnh đất nào. Khi nói đến lớp, phải nói cả hàm số lẫn miền mà ta đang xét.

## Ô cửa soát vé

"Thế được điểm cao thì có ích gì ạ?" Oliver hỏi. Định lý cũng giống như cáp treo: ở lối vào có người soát vé.

| Ta muốn có | Vé | Không có vé thì có thể gặp |
|---|---|---|
| Ở mọi chỗ đều đặt khít được tấm ván phẳng (Chương 4) | $C^1$ | Phễu có đầu nhọn, không tấm ván nào khít |
| Về đông trước hay về bắc trước đều như nhau (mục 6.2) | $C^2$ | Hai đạo hàm hỗn hợp là $-1$ và $1$ |
| Lấy $k$ đạo hàm liên tiếp theo thứ tự nào cũng được | $C^k$ | Chuyện như hàng trên, ở cấp cao hơn |

Hàng thứ ba suy ra từ hàng thứ hai. Trong một dãy $k$ bước, ta được đổi chỗ hai bước đứng cạnh nhau, và cứ đổi chỗ như thế thì từ thứ tự này ra được mọi thứ tự khác. Cầm vé tốt đến ô cửa rẻ hơn thì chẳng mất gì. Còn hàm số không có vé thì định lý không hứa gì cả, điều hay không hứa mà điều dở cũng không.

## Con đường đã đi

![Hình 8. Từ một bát canh đến một lớp hàm số. Mỗi bước xét lặp lại câu hỏi của bước trước, nhưng ở cấp đạo hàm cao hơn.](figs/08-vi.svg)

Oliver xúc tuyết đến tối. Dốc mới cao lên theo $\frac{x^3}{12}$, nên lúc đầu chẳng ai thấy gì. Giáo sư Abel ngồi xe lần thứ ba, qua chỗ nối thì giở sang trang, lên đến cuối dốc thì hỏi đã bắt đầu được chưa. Bác canh tuyết sơn số 2 lên cờ, rồi đóng xuống dưới bài thơ mà đường xe trượt nào của bác cũng treo:

::: {.verse}
**Bát canh giám khảo**

| Tay bảo: không có bậc.
| Ván bảo: chẳng có gờ.
| Canh ngồi yên một chỗ,
| Xe lướt nhẹ như tơ.
|
| Đến nơi bằng hóa võng,
| Chẳng gờ, bậc cũng không,
| Canh bỗng tung một sóng
| Ướt hết cả quần ông.
|
| Tay khen, tôi ghi nhận,
| Ván khen, tôi ghi rồi.
| Canh có yên trong bát
| Tôi mới dám lên ngồi.
:::

Xong việc, mọi người đặt cái khay với mấy bát không lên một đống tuyết tròn. Khay chỉ chạm đống tuyết ở một điểm và bắt đầu xoay. Tấm ván phẳng biết độ cao và độ dốc của một chỗ, nhưng không biết gì về độ cong. Muốn nằm khít trên một đống tuyết tròn, tấm ván phải có hình gì?

## Bí mật toán học

> Cho miền $U$ mà mỗi điểm của miền đều có cả một hình tròn nhỏ quanh điểm ấy nằm trong $U$, và cho hàm số $f$ trên $U$.
>
> **Lớp $C^k$.** $f$ thuộc $C^k(U)$ nếu mọi đạo hàm riêng của $f$ có cấp $0,1,\dots,k$ đều tồn tại và liên tục trên $U$. Đạo hàm cấp 0 là chính $f$. $f$ là **hàm trơn**, ký hiệu $f\in C^\infty(U)$, nếu $f$ thuộc mọi lớp $C^k(U)$.
>
> **Cái thang.**
>
> $$C^2\ \Rightarrow\ C^1\ \Rightarrow\ \text{khả vi}\ \Rightarrow\ C^0.$$
>
> Không mũi tên nào đảo ngược được.
>
> **Các quy tắc.** Nếu $f$ và $g$ thuộc $C^k(U)$ thì $f+g$ và $fg$ cũng thế, và $\frac fg$ cũng thế ở nơi $g$ khác 0. Hàm hợp của các hàm số thuộc lớp $C^k$ cũng thuộc $C^k$.
>
> **Thứ tự.** Trong lớp $C^k$, lấy liên tiếp đến $k$ đạo hàm riêng thì thứ tự không quan trọng.

Cách đọc các ký hiệu: $f\in C^2(U)$ đọc là "$f$ thuộc lớp $C^2$ trên $U$". "Liên tục" nghĩa là không nhảy. "Khả vi" nghĩa là ở mỗi chỗ đặt khít được một tấm ván phẳng, với sai số nhỏ so với bước đi. Mũi tên $\Rightarrow$ nghĩa là "từ đây suy ra".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $C^0$, $C^1$, $C^2$ | Bàn tay, ván trượt và bát canh | Nói chính xác một hàm số tốt đến mức nào |
| Dốc này là độ dốc của dốc kia | Bước nhảy lùi sang phải một cột | Tìm hàm số dừng lại ở đúng một lớp cho trước |
| Có độ dốc vẫn chưa đủ | Con đường run rẩy | Nhớ hỏi thêm xem độ dốc có nhảy không |
| Hàm trơn, $C^\infty$ | Không dụng cụ nào chê được | Đa thức, $e^x$, sin và cosin |
| Quy tắc cho tổng, tích, thương | Hàng rào ở chỗ mẫu số bằng 0 | Nhìn từng phần mà chấm điểm cả công thức |
| Lớp là tấm vé | Ô cửa ở ga cáp treo | Biết mình được dùng định lý nào |

## Thử nghĩ xem

1. Một đường xe trượt có độ cao $0$ đến chỗ nối, sau đó là $x^2+\frac{x}{100}$. Đường ấy được số mấy, và giám khảo nào nhận ra?
2. Hàm số $\frac{|x|\,x}{2}$ thuộc lớp nào? Độ cao của nó là $-\frac{x^2}{2}$ trước 0 và $\frac{x^2}{2}$ sau 0.
3. Hàm số $\frac{1}{x^2+y^2-1}$ trơn ở đâu, và bác canh tuyết phải dựng hàng rào ở đâu?

::: {.answers}
**Lời giải.** 1. Độ cao không nhảy, nhưng ngay sau chỗ nối độ dốc bắt đầu từ $\frac1{100}$ chứ không phải từ 0. Vậy đường ấy thuộc $C^0$ mà không thuộc $C^1$, và ván trượt nhận ra, nếu là ván đủ nhạy. 2. Độ dốc là $-x$ trước 0 và $x$ sau 0, tức là bằng khoảng cách đến 0, nên không nhảy. Độ cong là $-1$ ở phía trước và $1$ ở phía sau, nên có nhảy. Vậy hàm số thuộc $C^1$ mà không thuộc $C^2$. 3. Đây là thương của hai đa thức, nên hàm số trơn ở mọi chỗ mẫu số khác 0. Hàng rào phải chạy dọc theo đường tròn bán kính 1 quanh tâm.
:::

## Ghi chú lịch sử

**Một thanh gỗ.** Từ điển Century năm 1891 giải thích từ "spline" là một thanh gỗ hoặc cao su cứng uốn được, người vẽ kỹ thuật dùng để vạch những đường cong rộng, "nhất là trong ngành đường sắt". Năm 1946, I. J. Schoenberg đưa từ này vào toán học. Ngày nay, spline là đường cong ghép từ nhiều mảnh đa thức, ghép khéo đến mức tại các chỗ nối, mấy đạo hàm liền đều không nhảy. Nó là họ hàng của những con dốc Oliver đắp, và với nó, tại mỗi chỗ nối ta cũng phải nói rõ: khít đến đạo hàm cấp mấy.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (S)", MacTutor.*
