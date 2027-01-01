---
title: Chữ số cuối cùng
form: 2
quote: "Cân của quý khách có hỏng đâu. Trước nay cân chỉ lịch sự nên không nói ra. Chúng tôi đã chữa được tật ấy."
by: "Tiệm sửa cân, ghi ở mặt sau hóa đơn"
---

Thứ Sáu, chiếc cân được mang về, kèm một tờ hóa đơn, một lời xin lỗi và bốn chữ số sau dấu phẩy mà trước đó không có. Ông Edmund thích lắm, bèn lấy ngay tấm biển tiếp theo trong danh mục. Ông đặt bốn con số của tấm biển lên cân, từng số một, số nào cũng cân hai lần như vẫn cân mọi thứ. Ba số đầu, cả hai lần cân đều chỉ $1{,}0000$. Đến số ở góc dưới bên trái, cân chỉ $0{,}0000$. Lần thứ hai, cân chỉ $0{,}0001$.

Bao nhiêu năm nay hai lần cân chưa từng cãi nhau. Ông Edmund cân hai lần là để được đúng hai lần, còn gặp chuyện này thì ông chưa tính tới. Bây giờ trên quầy có hai tấm biển, mỗi lần cân một tấm:

$$A=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad B=\begin{pmatrix}1&1\\0{,}0001&1\end{pmatrix}$$

Trước buổi tối ông phải in vào danh mục xem máy này có những cầu thang nào. Lấy tấm biển nào thì có khác gì nhau không?

![Hình 1. Cùng một con số, cân hai lần. Không ai nói được số nào mới đúng.](figs/01-vi.svg)

## Một phần vạn, và cầu thang biến mất

Cô bé Alice không hiểu sao ông tái mặt đến thế. "Hai tấm chỉ khác nhau một phần vạn," cô nói. "Vậy cầu thang của chúng chắc cũng chỉ khác nhau chừng một phần vạn." Chuyện đời phần lớn là thế. Cưa tấm ván kệ hụt một sợi tóc thì được một cái kệ hụt một sợi tóc.

Tấm $A$ thì xong ngay. Trị riêng duy nhất là $1$. Bớt phần kéo giãn đi, $(x;\ y)$ còn lại $(y;\ 0)$, rồi $(0;\ 0)$. Dãy hạng là $2;\ 1;\ 0$, vậy $A$ là một cầu thang hai bậc.

Với tấm $B$, ta tìm trị riêng. Đa thức đặc trưng là

$$(t-1)^2-1\cdot0{,}0001=(t-1)^2-0{,}01^2,$$

và đa thức này bằng $0$ khi $t=1{,}01$ hoặc $t=0{,}99$. Hai số ấy khác nhau, nên có hai vector riêng. Ta thử lại xem. $B$ biến $(1;\ 0{,}01)$ thành $(1{,}01;\ 0{,}0101)$, đúng bằng $1{,}01$ lần mũi tên ấy. $B$ biến $(1;\ -0{,}01)$ thành $(0{,}99;\ -0{,}0099)$, đúng bằng $0{,}99$ lần mũi tên ấy. Vậy $B$ chéo hóa được. Tấm biển này chẳng có cầu thang hai bậc nào, mà có hai bậc rời.

| | Lần cân thứ nhất, $A$ | Lần cân thứ hai, $B$ |
|---|---|---|
| Góc dưới bên trái | $0$ | $0{,}0001$ |
| Các trị riêng | $1$ và $1$ | $1{,}01$ và $0{,}99$ |
| Mũi tên giữ nguyên hướng | một đường thẳng, qua $(1;\ 0)$ | hai đường thẳng, qua $(1;\ 0{,}01)$ và $(1;\ -0{,}01)$ |
| Cầu thang | một chiếc hai bậc | hai bậc rời |

Alice xem đi xem lại cái bảng. Tấm biển chỉ thay đổi một phần vạn. Trị riêng thay đổi một phần trăm, gấp một trăm lần. Còn cầu thang thì gãy làm đôi.

![Hình 2. Trên: hai mũi tên của tấm biển B, vẽ đúng như thật. Khó mà tách ra được. Dưới: vẫn hai mũi tên ấy, độ cao phóng lên mười lăm lần.](figs/02-vi.svg)

## Bưu điện mang trả lại

Vì sao lại là một phần trăm? Ta bớt số $1$ ở cả hai tấm biển rồi xem phần còn lại. Với $A$, đó là cầu thang: thứ nằm ở bậc 2 rơi xuống bậc 1, thứ nằm ở bậc 1 rơi xuống đất và mất. Với $B$, đoạn cuối khác đi. Mỗi nhịp biến $(x;\ y)$ thành $(y;\ 0{,}0001x)$. Thứ rơi khỏi bậc 1 không mất hẳn. Một phần vạn lại hiện ra trên bậc 2.

"Trả lại người gửi, phần còn lại chúng tôi giữ làm lệ phí," người đưa thư bảo.

Thử theo một cú đẩy qua hai nhịp. Phần ở trên rơi xuống rồi được mang trở lên, phần ở dưới được mang lên rồi rơi xuống. Sau hai nhịp, phần nào cũng đi đúng một vòng, và tất cả chỉ còn một phần vạn. Bây giờ giả sử có một mũi tên chỉ bị máy này kéo giãn, mỗi nhịp $s$ lần. Hai nhịp thì giãn $s^2$ lần. Vậy $s^2=0{,}0001$, nên $s$ là $0{,}01$ hoặc $-0{,}01$. Một nhịp chưa làm cú đẩy nhỏ đi một vạn lần. Nhịp ấy chỉ làm nhỏ đi một trăm lần, rồi nhịp sau làm nhỏ thêm một trăm lần nữa.

![Hình 3. Cầu thang của tấm biển B, có đường mang trả. Thứ rơi khỏi bậc 1 quay về bậc 2, nhưng chỉ còn một phần vạn. Sau hai nhịp, mọi thứ đi hết một vòng.](figs/03-vi.svg)

Với cầu thang $n$ bậc cũng vậy, chỉ khác là một vòng mất $n$ nhịp. Gọi số nhỏ ở góc dưới bên trái là $\varepsilon$. Đó là chữ Hy Lạp epsilon, người ta hay dùng cho những thứ rất nhỏ. Sau $n$ nhịp, mọi thứ bị nhân với $\varepsilon$. Vậy mỗi hệ số kéo giãn $s$ thỏa mãn

$$s^n=\varepsilon.$$

Mọi số $s$ như vậy đều xuất hiện thật, và mũi tên ứng với $s$ là $(1;\ s;\ s^2;\ldots;\ s^{n-1})$. Một nhịp đẩy các số sang trái một chỗ và đưa $\varepsilon\cdot1=s^n$ vào cuối, tức là đúng $s$ lần mũi tên ấy. Trên trường số phức có $n$ căn khác nhau, và chúng nằm trên một đường tròn quanh số $0$. Vậy cầu thang $n$ bậc vỡ thành $n$ bậc rời.

![Hình 4. Tám con số ở nơi trước đây chỉ có một. Cầu thang có tám bậc ứng với số 0, còn số nhỏ trong góc là một phần trăm triệu. Đường tròn có bán kính 0,1.](figs/04-vi.svg)

Cầu thang càng dài thì càng tệ. Nhiều chương trình máy tính giữ chừng mười sáu chữ số, nên một số gần $1$ có thể sai khoảng $10^{-16}$. Một sai số như thế rơi đúng vào góc của một cầu thang thì gây ra chuyện này:

| Số bậc $n$ | Sai số trên tấm biển | Trị riêng lệch đi |
|---:|---:|---:|
| 2 | $10^{-16}$ | $10^{-8}$ |
| 4 | $10^{-16}$ | $10^{-4}$ |
| 8 | $10^{-16}$ | $0{,}01$ |
| 16 | $10^{-16}$ | $0{,}1$ |

Thử lại hàng cuối: lấy $0{,}1$ nhân với chính nó đến khi đủ mười sáu thừa số thì được $10^{-16}$.

![Hình 5. Trị riêng lệch bao xa khi sai số là mười lũy thừa −16. Lên một vạch là gấp một trăm lần. Cầu thang ngắn nhất lệch ít nhất.](figs/05-vi.svg)

## Cân tốt hơn

"Vậy tôi cần thêm chữ số," ông Edmund nói, tay đã viết thư cho tiệm sửa cân.

Giả sử cân có tám chữ số. Cân sẽ chỉ $0{,}00000000$ rồi $0{,}00000001$, và trị riêng của tấm biển thứ hai là $1{,}0001$ và $0{,}9999$. Với mười sáu chữ số thì chúng cách $1$ có $10^{-8}$. Các trị riêng mỗi lúc một gần $1$. Nhưng cầu thang không vì thế mà liền lại dần dần. Sai số nhỏ đến mấy, miễn là khác $0$, thì vẫn là hai bậc rời.

Hay ít ra số $1$ phía trên đường chéo có thể nhỏ dần, đến lúc chẳng ai để ý nữa? Cũng không được. Trong khối Jordan, chỗ ấy là số $1$, nếu không thì chẳng có cầu thang. Ngay cả $\begin{pmatrix}1&0{,}0001\\0&1\end{pmatrix}$ cũng có nguyên một cầu thang hai bậc. Bớt phần kéo giãn đi, tấm biển ấy biến $(0;\ 1)$ thành $(0{,}0001;\ 0)$, rồi vector này rơi về vector 0. Cứ lấy đúng hai vector ấy làm hai bậc. Khi đó bậc trên rơi đúng xuống bậc dưới, và trong cơ sở này chỗ ấy là số $1$. Giữa một cầu thang và hai bậc rời không có gì ở lưng chừng. Người ta nói: dạng chuẩn Jordan **không liên tục**. Tấm biển thay đổi một chút, nhỏ tùy ý, cũng đủ làm dạng chuẩn nhảy sang dạng khác.

::: {.verse}
**Cân tinh hơn**

| Toàn không sau dấu phẩy,
| Cầu thang đứng nguyên lành.
| Một chữ số vừa nảy,
| Cầu thang gãy tan tành.
|
| Mua cân tinh hơn vậy,
| Soi kỹ từng hàng xa.
| Vẫn ở hàng cuối ấy,
| Số một lại ló ra.
:::

Suốt buổi sáng Oliver chưa nói câu nào. "Vậy thì mình không thể biết được," bây giờ cậu mới lên tiếng. "Cân này không biết, cân tốt hơn cũng không. Mặt số chỉ $0{,}0000$ thì sau chữ số cuối vẫn có thể còn cái gì đó."

Cậu chờ có người sửa. Chẳng ai sửa cả. Giáo sư Abel lật sang trang mới, chép nguyên câu ấy, bên cạnh ghi tên Oliver.

Nhưng có một điều thì đôi khi biết chắc được. Giả sử không sai số nào trong mức cho phép của chiếc cân làm cho hai trị riêng của tấm biển bằng nhau được. Khi ấy chắc chắn không có cầu thang hai bậc nào. Nhưng điều này phải tính ra từ các con số trên tấm biển, như ở câu hỏi 3 bên dưới. Chỉ thấy các trị riêng có vẻ cách xa nhau thì chưa đủ. Một cầu thang $52$ bậc ứng với số $0$, có sai số $2^{-52}$ trong góc, thì có cả $0{,}5$ và $-0{,}5$ trong số các trị riêng, mà sai số ấy nhỏ hơn một phần triệu tỉ. Vậy các số đo được đôi khi chứng tỏ được là *không có* cầu thang, còn chứng tỏ là có thì không bao giờ. Sát bên mỗi tấm biển có cầu thang, gần đến mấy cũng được, đều có những tấm không có: chỉ cần cộng vào các số trên đường chéo của dạng chuẩn Jordan mấy hạt bụi khác nhau là chúng đôi một khác nhau.

## Hai ngăn kéo

Thế năm truyện vừa rồi là công cốc ư? Quầy của ông Edmund có hai ngăn kéo, và câu trả lời nằm ở đó.

Ngăn trên đựng những tấm biển **chính xác**. Trên đó là số nguyên, phân số hoặc chữ, không phải số ai cân được. Tấm biển sau màn hôm trước thuộc loại này, Số Tám cũng vậy. Tấm biển của phép lấy đạo hàm trên các đa thức cũng thế, và mọi tấm biển trong các chứng minh. Ở đây ta tính hạng chính xác và được cầu thang, chẳng có chữ số cuối cùng nào. Nếu có người bảo con số ấy *đúng là* $0{,}0001$ thì đó cũng là chính xác, và câu trả lời là hai bậc rời.

Ngăn dưới đựng những tấm biển **đo được** và **đã làm tròn**. Ở đây ta không hỏi cầu thang mà hỏi câu khác: tấm biển gần nhất có hạng thấp hơn cách đây bao xa? Câu ấy trả lời được, và tấm biển thay đổi ít thì câu trả lời cũng thay đổi ít. Các giá trị suy biến cho biết điều đó (quyển A1, Chương 13). Nhưng trước hết phải bớt đi số nào? Hai trị riêng $1{,}01$ và $0{,}99$ đều lệch khá nhiều, nhưng lấy trung bình cộng thì hai phần lệch bù nhau, và ta được $1$. Với $B-I$, các giá trị suy biến là $1$ và $0{,}0001$. Vậy cách đó $0{,}0001$ có một tấm biển hạng 1, chính là $A-I$. Sau đó bạn phải tự nói ra: khoảng cách nào thì bạn vẫn coi là $0$. Đó gọi là **sai số cho phép**, và phải ghi kèm vào câu trả lời. Các chương trình tính trị riêng thường không đụng đến cầu thang. Chúng xoay các trục, vẫn giữ cho vuông góc với nhau, cho đến khi dưới đường chéo chính chỉ còn số 0. Đó là dạng Schur, sẽ gặp ở Chương 9.

![Hình 6. Hai ngăn kéo. Ngăn trên là những tấm biển biết chính xác. Ngăn dưới là những tấm đã đem đo.](figs/06-vi.svg)

Ông Edmund in: "Một cầu thang hai bậc, theo như cân được." Giáo sư Abel chỉ chịu cho in thế nếu có ghi kèm sai số cho phép, nên ông Edmund thêm rằng ở tiệm này, một phần vạn coi như không có gì. Rồi để công bằng với cả hai bên, ông cân con số ấy lần thứ ba. Cân chỉ $0{,}0000$. Ông yên tâm đi ngủ, hai phiếu thuận, một phiếu chống.

## Con đường đã đi

![Hình 7. Con đường đã đi.](figs/07-vi.svg)

Sáng hôm sau có một lá thư dưới khe cửa, lần này không qua bưu điện. Ông hàng xóm tầng dưới đã tự tay nhét vào. Ông Edmund bán cho ông ấy một cầu thang mang số $0{,}9$ và cam kết bằng giấy rằng cứ mỗi nhịp, tiếng ồn chỉ còn chín phần mười. "Thế mà càng lúc càng *to*," ông hàng xóm viết. Mỗi nhịp bớt đi một phần mười, sao lại to lên được?

## Bí mật toán học

> **Cầu thang có sai số.** Cho $n\geq2$ và $\varepsilon\neq0$. Lấy khối $J_n(\lambda)$ và đặt $\varepsilon$ vào góc dưới bên trái. Ma trận mới có đa thức đặc trưng $(t-\lambda)^n-\varepsilon$.
>
> **Trị riêng lệch bao xa.** Trên trường số phức, ma trận này có $n$ trị riêng khác nhau, số nào cũng cách $\lambda$ một khoảng $|\varepsilon|^{1/n}$. Vậy ma trận này chéo hóa được.
>
> **Không liên tục.** Vì thế dạng chuẩn Jordan có thể nhảy sang dạng khác dù các số trên ma trận thay đổi ít bao nhiêu tùy ý. Từ các số đã làm tròn, không thể chứng minh là có một khối cỡ $2$ trở lên.
>
> **Người ta làm gì thay vào đó.** Với số chính xác thì tính dạng chuẩn Jordan bằng số chính xác. Với số đã làm tròn thì dùng giá trị suy biến và dạng Schur, kèm một sai số cho phép.

$|\varepsilon|^{1/n}$ là số dương có lũy thừa $n$ bằng $|\varepsilon|$. Khi $\varepsilon$ rất nhỏ và $n$ lớn, số này lớn hơn $|\varepsilon|$ nhiều. Từ $n=3$ trở đi, trong $n$ trị riêng ấy luôn có những số không phải là số thực, nên trên trường số thực ta bị thiếu trị riêng. Nếu thay $0{,}0001$ bằng $-0{,}0001$ thì ngay với $n=2$ đã thiếu, vì $(t-1)^2=-0{,}0001$ không có nghiệm thực.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Sai số trong góc | Bưu điện mang trả một chút lên bậc trên cùng | Một vòng mất $n$ nhịp, nên $s^n=\varepsilon$ |
| $\varepsilon^{1/n}$ | Tám con số trên đường tròn, trước đây chỉ có một | Cho biết trị riêng của cầu thang lệch bao xa |
| Không liên tục | Một cầu thang hoặc hai bậc rời, không có lưng chừng | Không chiếc cân nào chứng tỏ được là có cầu thang |
| Hai ngăn kéo | Trên là tấm biển chính xác, dưới là tấm đem đo | Biết lúc nào nên hỏi câu nào |

## Thử nghĩ xem

1. Cân chỉ $1$, $1$ và $1$, còn góc dưới bên trái là $0{,}0004$. Tấm biển này có những trị riêng nào, và giữ nguyên những hướng nào?
2. Một cầu thang ba bậc ứng với số $0$ có thêm $0{,}001$ trong góc. Các trị riêng lệch bao xa? Có mấy trị riêng là số thực?
3. Có người đo được tấm biển $\begin{pmatrix}2&5\\0&3\end{pmatrix}$. Mỗi số có thể sai nhiều nhất $0{,}0001$. Tấm biển thật có thể có một cầu thang hai bậc không?

::: {.answers}
**Lời giải.**

1. $(t-1)^2=0{,}0004=0{,}02^2$, nên hai trị riêng là $1{,}02$ và $0{,}98$. Các hướng được giữ là hướng của $(1;\ 0{,}02)$ và $(1;\ -0{,}02)$.
2. $s^3=0{,}001$, nên cả ba đều cách $0$ một khoảng $0{,}1$. Chỉ có một số thực, chính là $0{,}1$. Hai số kia nằm trên đường tròn bán kính $0{,}1$.
3. Không. Với tấm biển có các hàng $a;\ b$ và $c;\ d$, hai trị riêng chỉ bằng nhau khi $(a-d)^2+4bc=0$. Ở đây $a-d$ nằm giữa $-1{,}0002$ và $-0{,}9998$, nên bình phương ít nhất là $0{,}9996$. Còn $4bc$ ít nhất là $-4\cdot5{,}0001\cdot0{,}0001$, lớn hơn $-0{,}0021$. Tổng ấy luôn dương.
:::

## Ghi chú lịch sử

**Câu hỏi khó cho máy tính.** Tháng 10 năm 1976, Gene Golub và James Wilkinson đăng trên tạp chí SIAM Review một bài dài bốn mươi hai trang về việc tính dạng chuẩn Jordan bằng máy. Bài có tên là "Ill-Conditioned Eigensystems and the Computation of the Jordan Canonical Form". Hai ông viết rằng khi có sai số làm tròn, người ta thậm chí không xác định được một ma trận có khuyết hay không, tức là có cầu thang nào dài hơn một bậc hay không. Dù vậy, bài báo vẫn bàn về mấy phương pháp để tính. Bên cạnh đó là một lối đi khác: tính cho mỗi không gian con bất biến một cơ sở xác định rõ ràng, thường là cơ sở có các vector vuông góc với nhau, và để yên các cầu thang.

*Nguồn: G. H. Golub và J. H. Wilkinson, SIAM Review 18 (1976), trang 578 đến 619, phần tóm tắt.*
