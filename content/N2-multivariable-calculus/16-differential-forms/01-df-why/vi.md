---
title: Bốn định luật trên một chiếc bàn
form: 2
quote: "Ba mươi năm tôi buộc bưu kiện, chưa ai hỏi sợi dây buộc nghĩ gì về thứ nằm bên trong."
by: "Cô nhân viên quầy bưu kiện"
---

Trong ngăn kéo còn đúng một mảnh nhãn, mà trên bàn còn bốn món đồ phải cất.

Sáng mai nhà gỗ sẽ đóng cửa nghỉ đông. Trước lúc ấy bàn bếp phải trống. Chiếc bàn này rộng đến mức không lọt qua cửa nào, vì ngày xưa người ta dựng nhà quanh nó. Cả năm trời, ai đi ngang cũng để lại trên bàn một thứ: cái chuông, tấm ván cong, hai bát xúp, chiếc chong chóng giấy. Bà Sevlumma, người vẽ bản đồ vùng núi này, cầm tờ danh sách đọc xem món nào về chỗ nào, còn Alice và Oliver thì mang đi cất.

Gần chín giờ tối, trên bàn còn lại một sợi dây thừng, một luống rau trồng trong khay nướng bánh, một tấm lưới căng trên vành tròn và một cái hộp. Theo danh sách, bốn thứ này nằm chung một ngăn kéo, và ngăn kéo thì dán một nhãn. Trên nhãn phải ghi điều người ta biết về những thứ ở trong.

Mảnh nhãn dài bằng ngón tay cái. Có câu nào đúng cho cả dây thừng, luống rau, tấm lưới lẫn cái hộp, mà lại viết vừa một ngón tay cái?

## Bên trái ghi biên, bên phải ghi phía trong

Alice viết nháp lên giấy gói hàng. Với mỗi món, cô ghi bên trái những gì tìm thấy ở biên, bên phải những gì tìm thấy ở phía trong.

*Sợi dây* từng nằm trên bản đồ quanh nhà gỗ, từ chỗ trũng $(-1;-1)$ tới đỉnh $(1;1)$. Biên của một sợi dây rất nhỏ: chỉ là hai đầu dây. Chỗ trũng cao 800 mét, đỉnh cao 1600 mét. Đầu cuối mang dấu cộng, đầu xuất phát mang dấu trừ, nên biên cho ta $1600-800=800$. Còn ở trong, dọc theo dây, ta lên cao dần từng đoạn. Đi qua $(-1;0)$, nhà gỗ $(0;0)$ và $(1;0)$ thì các độ cao là 800, 1000, 1200, 1400, 1600, nên các đoạn lên cộng lại là $200+200+200+200=800$. Lối khác có thể có đoạn xuống dốc, và đoạn ấy mang dấu trừ. Ở Chương 12, đường nào từ chỗ trũng lên đỉnh cũng cho 800.

*Luống rau* dài 2, rộng 1. Tại điểm $(x;y)$, gió thổi về đông mạnh $y^2$ và về bắc mạnh $3xy$. Ta đi một vòng, luống rau ở bên trái, và cộng xem gió thổi dọc theo đường đi được bao nhiêu. Ở cạnh nam, $y=0$, không có gió dọc đường: 0. Ở cạnh đông, $x=2$, đi về bắc ta gom $6y$ từ $y=0$ tới $y=1$, được 3. Ở cạnh bắc, gió mạnh 1 thổi về đông, còn ta đi 2 về tây: $-2$. Ở cạnh tây, $x=0$: 0. Cả thảy biên cho $0+3-2+0=1$. Ở phía trong, thả vào mỗi chỗ một bánh xe nhỏ thì gió làm nó quay; thứ ta cộng chính là độ quay ấy, gọi là độ xoáy. Đó là tốc độ tăng của $3xy$ khi sang đông, trừ tốc độ tăng của $y^2$ khi lên bắc: $3y-2y=y$. Trung bình là $\frac12$, trên diện tích 2, nên được 1.

![Hình 1. Sợi dây trên bản đồ quanh nhà gỗ và luống rau với bốn cạnh. Màu xanh là thứ được cộng ở biên, màu cam là thứ được cộng ở phía trong. Độ cao 800 mét của chỗ trũng mang dấu trừ, vì sợi dây xuất phát từ đó.](figs/01-vi.svg)

*Tấm lưới* căng trên vành tròn bán kính 1, trong ngọn gió $(z;x;y)$ của Chương 15. Dọc theo vành thì $z=0$, và gió $(0;x;y)$ cho $\oint x\,dy$, tức là diện tích mà vành bao quanh: $\pi$. Còn độ xoáy của gió này ở đâu cũng là $(1;1;1)$. Bao nhiêu phần của nó đi qua lưới thì chương ấy đã tính, và cũng được $\pi$.

*Cái hộp* có cạnh 1, một góc ở $(0;0;0)$, và dòng nước $(x;y;z)$ chảy qua nó. Biên của hộp là lớp vỏ gồm sáu mặt. Qua mặt $x=1$, nước mang ra 1; qua mặt $x=0$ thì không có gì. Hai cặp mặt kia cũng thế, nên biên cho 3. Ở phía trong, chỗ nào cũng có một nguồn nước mạnh $1+1+1=3$, mà thể tích là 1. Vậy cũng là 3.

![Hình 2. Tấm lưới trên vành và cái hộp trong dòng nước. Biên vẫn màu xanh: cái vành, và vỏ hộp với sáu mặt. Màu cam là độ xoáy đi qua lưới và dòng nước chảy ra qua vỏ hộp. Ba mặt khuất ở phía sau, và qua đó không có gì chảy ra.](figs/02-vi.svg)

| Món đồ | Biên của nó | Ở biên ta cộng | Ở trong ta cộng | Cả hai cho |
|---|---|---|---|---:|
| dây thừng | hai đầu, $+$ và $-$ | độ cao | các đoạn lên dốc | $800$ |
| luống rau | bốn cạnh, rau ở bên trái | gió dọc theo | độ xoáy | $1$ |
| tấm lưới | vành tròn | gió dọc theo | độ xoáy đi qua lưới | $\pi$ |
| cái hộp | sáu mặt, nhìn từ ngoài | nước đi qua | các nguồn | $3$ |

Mỗi dòng là một định luật, và mỗi định luật có tên riêng. Dòng đầu là định lý gradient của Chương 12; khi sợi dây nằm thẳng trên trục số thì đó là định lý cơ bản của tập N1. Ba dòng sau mang tên Green, Stokes và Gauss.

## Con mèo nằm xuống

Tờ giấy gói nằm trên bàn, được ngọn đèn sưởi ấm, và thế là Euclid nằm lên. Euclid là mèo đen, mà lại là mèo dài. Thân nó che bốn món đồ ở bên trái, còn cái đuôi che bốn con số ở bên phải.

![Hình 3. Bảng của Alice sau khi con mèo nằm lên. Tên các món đồ và các con số đã khuất, còn bốn dòng chữ thì cùng một kiểu.](figs/03-vi.svg)

Alice định bế nó đi, rồi lại để nó nằm yên. Các món đồ và các con số đã bị che, mà dòng nào cũng vẫn đọc được: *trên biên ta cộng một thứ, ở phía trong ta cộng thứ được làm ra từ nó, và hai tổng bằng nhau.*

::: {.verse}
**Con mèo để lại gì**

| Bốn vật theo bốn luật
| Chép thành một bảng dài.
| Mèo đen nằm lên giấy,
| Che tên, chẳng chừa ai.
|
| Dây, luống rau biến mất,
| Lưới, hộp cũng theo đi.
| Chỉ còn trơ mấy chữ,
| Đọc lên thấy cũng kỳ:
|
| Cứ cộng ngoài biên ấy,
| Hoặc cộng ở bên trong,
| Hai đường cùng một số.
| Bốn luật còn một dòng.
:::

"Nhưng thứ gì được làm ra từ thứ gì?" Oliver hỏi. Từ ngày gửi nhầm một con ngỗng tới nhà bà cô khác, cậu rất kỹ tính với các loại nhãn. "Từ độ cao, cậu làm ra đoạn lên dốc. Từ gió, cậu làm ra độ xoáy, còn từ dòng nước thì ra nguồn. Thế thì phải ba cỗ máy chứ."

Hỏi thế là đúng, và nhìn kỹ thì còn rắc rối hơn. Hãy lấy cùng một trường mũi tên, tức là trường vector, $(x;y;z)$. Nếu coi đó là dòng nước chảy qua các mặt hộp thì chỗ nào cũng có nguồn bằng 3. Nếu coi đó là gió thổi dọc theo người đi trên một cái vành thì chẳng được gì: độ xoáy của nó là $(0;0;0)$. Vậy chưa nói dùng các mũi tên ấy vào việc gì thì chẳng ai biết cỗ máy phải làm ra thứ gì từ chúng.

![Hình 4. Cùng những mũi tên ấy, nhìn từ trên xuống. Bên trái, có người đi và cộng phần gió thổi dọc theo đường mình. Bên phải, có người đứng ở hàng rào và cộng phần đi băng qua rào.](figs/04-vi.svg)

Giáo sư Abel đang lau hai bát xúp. Ông bảo vậy thì đừng hỏi các mũi tên. Hãy hỏi cái đứng dưới dấu tích phân, vì ở đó đã ghi sẵn ta làm gì với chúng. "Dọc theo" nghĩa là ta đưa vào một bước đi, và con số nhận được tùy vào bước ấy. "Băng qua" nghĩa là ta đưa vào một ô cửa sổ nhỏ, mà ô cửa thì có hai hướng, chẳng hạn hướng ngang và hướng dọc, nên phải có hai bước. Một thứ như vậy, ở mỗi điểm chờ đủ một số bước rồi trả lại một con số, được gọi là một **dạng vi phân**. Chữ "dạng" ở đây không nói về hình dạng của vật nào cả.

| Thứ được cộng | Nó chờ | Cộng trên | Cỗ máy làm từ nó ra |
|---|---|---|---|
| độ cao | không bước nào | các điểm | độ lên dốc, cho một bước |
| gió dọc theo | một bước | dây, vành | độ xoáy, cho hai bước |
| nước băng qua | hai bước | luống rau, lưới, vỏ hộp | nguồn, cho ba bước |

Giờ thì một cỗ máy là đủ. Nó nhận vào một dạng, và làm ra một dạng chờ thêm một bước nữa.

## Một câu

Oliver nắn nót viết bằng cỡ chữ nhỏ nhất của mình:

$$\int_M d\omega=\int_{\partial M}\omega.$$

Ở đây $M$ là món đồ trên bàn, món nào cũng được, còn $\partial M$ là biên của nó. Từ trước tới nay, chữ $\partial$ tròn là dấu của đạo hàm riêng. Đứng trước một vật như tấm lưới thì nó có nghĩa là "biên của". Chữ Hy Lạp $\omega$, đọc là ômêga, chỉ cái dạng, tức là thứ được cộng trên biên. Chữ $d$ là cỗ máy. Dấu $\int$ nghĩa là "cộng hết trên", còn với hai đầu của sợi dây thì đó chỉ là "cuối trừ đầu".

Từng ấy chữ nằm gọn trên mảnh nhãn, vẫn còn chỗ để xỏ dây.

Ngoài chuyện đỡ tốn mực, ta được thêm gì? Một là câu này đúng cả khi không có núi nào để hình dung. Người xếp hàng lên lưng bốn con la phải nhớ bốn con số, tức là có bốn hướng. Độ xoáy cần một số cho mỗi cặp hướng: 12, 13, 14, 23, 24, 34. Đó là sáu số, mà mũi tên trong bốn hướng thì chỉ có bốn số. Vậy ở đó độ xoáy không còn là mũi tên, nhưng câu trên nhãn vẫn đúng. Hai là các dạng tự lo lấy chuyện dấu cộng dấu trừ, và truyện thứ ba của chương sẽ kể chúng làm thế nào.

Còn bây giờ thì chưa có gì được chứng minh. Ta có bốn định luật từ bốn chương trước, và một câu trông giống cả bốn. Câu ấy đúng cho hình lập phương, và cho mọi thứ ghép được từ những hình lập phương uốn cong: đó là việc của truyện thứ sáu. Cỗ máy $d$ làm gì với một dạng thì truyện thứ tư sẽ nói.

## Biên của biên

"Thế biên của cái vành là gì?" Oliver hỏi, vì cậu vốn đã làm gì là làm cho trọn. Cậu lần một ngón tay theo vành để tìm chỗ hết. Sau vòng thứ ba, cậu trả cái vành lại.

Vành tròn không có đầu nào. Vỏ hộp cũng không có mép: cứ bò trên đó mãi cũng chẳng tới chỗ nào phải dừng. Luống rau thoạt nhìn có vẻ khác, vì biên của nó gồm bốn cạnh, mà mỗi cạnh thì có hai đầu. Nhưng hãy đếm, đầu cuối mang dấu cộng, đầu xuất phát mang dấu trừ, như với sợi dây.

| Góc | Cạnh đi tới | Cạnh rời đi | Cộng lại |
|---|---:|---:|---:|
| $(0;0)$ | cạnh tây $+1$ | cạnh nam $-1$ | $0$ |
| $(2;0)$ | cạnh nam $+1$ | cạnh đông $-1$ | $0$ |
| $(2;1)$ | cạnh đông $+1$ | cạnh bắc $-1$ | $0$ |
| $(0;1)$ | cạnh bắc $+1$ | cạnh tây $-1$ | $0$ |

![Hình 5. Bốn cạnh của luống rau, vẽ tách nhau ra một chút. Ở mỗi góc có một cạnh đi tới và một cạnh rời đi.](figs/05-vi.svg)

Ai đi một vòng quanh vật gì thì đến mỗi góc bao nhiêu lần là rời góc ấy bấy nhiêu lần. Vậy biên thì không còn biên:

$$\partial(\partial M)=\varnothing.$$

Ký hiệu $\varnothing$ là tập rỗng, nghĩa là chẳng có gì. Với vỏ của cái hộp, truyện thứ sáu sẽ đếm từng thanh một.

## Con đường đã đi

![Hình 6. Từ một mảnh nhãn tới một câu.](figs/06-vi.svg)

Bà Sevlumma buộc mảnh nhãn vào ngăn kéo. Ở mặt sau, giáo sư Abel đã viết thêm mấy dòng bút chì:

::: {.verse}
**Ghi cho ngăn kéo**

| Sợi dây có cuối, có đầu,
| Luống rau bốn cạnh nối nhau thành vòng.
| Lưới treo vành sắt cong cong,
| Hộp vuông có vỏ kín trong kín ngoài.
| Cộng theo biên, dẫu ngắn dài,
| Cộng trong cũng vậy, chẳng sai số nào.
| Còn biên của chính biên sao?
| Góc nào cũng một lối vào, lối ra.
:::

Ngăn kéo đã đóng mà Alice vẫn đứng trước nó. Cái vật tên là $\omega$ thì ở bàn này chưa ai nhìn kỹ. Một thứ ngồi yên tại một điểm, chờ một bước đi rồi biến bước ấy thành con số, thì trông ra sao?

## Bí mật toán học

> **Một câu duy nhất, định lý Stokes tổng quát:** $\displaystyle\int_M d\omega=\int_{\partial M}\omega$. Ở đây $M$ là một mảnh bị chặn có $k$ hướng, đã quy định chiều nào là dương; $\partial M$ là biên của nó; $\omega$ là một dạng chờ $k-1$ bước; và $d\omega$ là dạng chờ $k$ bước, làm ra từ $\omega$.
>
> **Đường cong $C$ từ $A$ tới $B$** ($k=1$): $\displaystyle\int_C\nabla f\cdot d\mathbf r=f(B)-f(A)$.
>
> **Định lý Green, miền phẳng $D$** ($k=2$): $\displaystyle\iint_D\Bigl(\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\Bigr)dA=\oint_{\partial D}P\,dx+Q\,dy$.
>
> **Định lý Stokes, mặt $S$ trong không gian** ($k=2$): $\displaystyle\iint_S\operatorname{rot}\mathbf F\cdot d\mathbf S=\oint_{\partial S}\mathbf F\cdot d\mathbf r$.
>
> **Định lý Gauss, khối $E$** ($k=3$): $\displaystyle\iiint_E\operatorname{div}\mathbf F\,dV=\iint_{\partial E}\mathbf F\cdot d\mathbf S$.
>
> **Biên của biên** là rỗng: $\partial(\partial M)=\varnothing$.

Ở mỗi dòng, vế trái là phía trong, vế phải là biên. Mũi tên $\nabla f$ gồm các độ dốc của $f$. Trong trường phẳng $(P;Q)$, số đầu là gió về đông, số sau là gió về bắc. $\operatorname{rot}$ là độ xoáy, sách tiếng Anh viết là curl; $\operatorname{div}$ là nguồn, tức là độ phân kỳ. $d\mathbf r$ là một bước nhỏ, còn $d\mathbf S$ là cây sào của một ô cửa nhỏ: một mũi tên đứng vuông góc với ô cửa và dài bằng diện tích ô cửa. Các dấu được quy định trước. Với sợi dây, đầu cuối mang dấu cộng, đầu xuất phát mang dấu trừ. Quanh một miền phẳng thì đi sao cho miền nằm bên trái. Với tấm lưới, ta chọn cây sào dựng ở phía nào, rồi bàn tay phải cho biết chiều đi quanh vành. Với vỏ hộp, cây sào hướng ra ngoài. Các hàm phải có đạo hàm liên tục trên cả $M$, kể cả biên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một khuôn chung | Con mèo nằm trên giấy gói | Nhớ bốn định luật như một |
| Biên của đường cong | Hai đầu dây, cộng và trừ | Thấy định lý của tập N1 là trường hợp đầu tiên |
| Dọc theo hay băng qua | Cùng những mũi tên, một người đi và một hàng rào | Biết đang nói tới đạo hàm nào |
| Dạng vi phân | Một thứ chờ những bước đi | Gọi bằng một tên mọi thứ được cộng |
| $\partial$ và $d$ | Biên, và cỗ máy | Đọc to được câu trên nhãn |
| Biên của biên | Một cạnh tới, một cạnh đi | Biết rằng chẳng còn gì sót lại |

## Thử nghĩ xem

1. Hãy viết định lý của tập N1 cho $G(x)=x^3$ trên đoạn từ $1$ tới $2$ theo mẫu của mảnh nhãn. $M$ là gì, $\partial M$ cùng các dấu là gì, $\omega$ là gì, và được số mấy?
2. Trong năm hướng, độ xoáy cần một số cho mỗi cặp hướng. Cả thảy bao nhiêu số? Và có bao nhiêu hướng thì số cặp đúng bằng số hướng?
3. Một sợi dây khác nằm thành vòng tròn, đầu cuối buộc vào đầu xuất phát. Biên của nó nói gì về các đoạn lên dốc dọc theo dây?

::: {.answers}
**Lời giải.** 1. $M$ là đoạn $[1;2]$. Biên là hai điểm, điểm $2$ mang dấu cộng, điểm $1$ mang dấu trừ. Dạng $\omega$ là hàm $G$, không chờ bước nào, còn $d\omega$ làm ra từ độ dốc $3x^2$ của nó. Cả hai vế cho $2^3-1^3=7$. 2. Các cặp là 12, 13, 14, 15, 23, 24, 25, 34, 35, 45, vậy là mười. Với $n$ hướng có $\frac{n(n-1)}2$ cặp, và số ấy chỉ bằng $n$ khi $n=3$. Bởi thế, ở vùng núi của chúng ta độ xoáy trông giống một mũi tên. 3. Sợi dây không còn đầu cuối lẫn đầu xuất phát, nên biên của nó rỗng và cho $0$. Đi hết một vòng thì mọi đoạn lên và xuống cộng lại bằng $0$.
:::

## Ghi chú lịch sử

**Nói thoáng qua.** Năm 1899, trong tập ba của bộ sách về cơ học thiên thể, Henri Poincaré viết ra một định lý Stokes cho số hướng bất kỳ: mỗi dạng có một dạng khác đi kèm, chờ thêm một bước, và tổng của dạng thứ nhất trên biên bằng tổng của dạng thứ hai ở phía trong. Ông còn ghi rằng làm việc ấy hai lần thì "không cho gì cả". Nhà toán học Hans Samelson, người đi tìm nơi xuất hiện đầu tiên của những định lý này, nhận xét rằng Poincaré nói cả hai điều rất thoáng qua. Trước đó nữa, năm 1889, Vito Volterra đã phát biểu một công thức như vậy bằng cách nói khác.

*Nguồn: H. Samelson, "Differential Forms, the Early Days; or the Stories of Deahna's Theorem and of Volterra's Theorem", The American Mathematical Monthly 108 (2001), trang 522 đến 530.*
