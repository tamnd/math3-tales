---
title: Bồn nước đầy nút bấc
form: 2
quote: "Tôi có ngủ đâu. Tôi đợi cái nút bấc nghĩ cho xong đấy chứ."
by: "Oliver, cầm một chiếc mũ, đứng nhầm chỗ"
---

Những nút bấc trong bồn nước cũ đều bị buộc chỉ xuống đáy, nên chẳng đi đâu được. Việc duy nhất chúng làm được là xoay. Trên mỗi nút có một vạch trắng, và nước xoay nút bấc cho đến khi vạch ấy chỉ đúng hướng nước muốn đi.

Bồn nằm trong nhà giặt ở đầu thung lũng, dài 3 mét, rộng 7 mét. Nước suối chảy vào qua những lỗ dọc suốt bức tường phía tây và chảy ra qua tấm lưới sắt dọc bức tường phía đông. Vật gì nổi trên mặt nước cũng trôi về phía đông, lúc nào cũng đúng một mét mỗi phút. Nhưng đáy bồn lổn nhổn đá cũ. Đá đẩy nước dạt thêm lên phía bắc hoặc xuống phía nam, chỗ thì một chút, chỗ thì rất nhiều.

Ngồi trên thành bồn là bác Lummane, một người đi bộ gầy gò, kiên nhẫn, mặc áo khoác xám. Mỗi ngày bác đi một nửa quãng đường còn lại. Đã một tuần nay bác đi dọc thành bồn, từ tường phía tây đến tấm lưới, và chỉ còn hơn 2 xentimét nữa. Đi như thế thì có nhiều thì giờ ngắm nút bấc. Cô bé Alice và Oliver thì mang theo hai nút bấc không buộc chỉ. Chương 16 khép lại bằng một câu hỏi: chỉ biết một vật đang thay đổi thế nào thì có biết được ngày mai vật ấy ra sao không? Những nút bấc buộc chỉ chỉ cho biết nước đang đổi hướng thế nào. Liệu chúng có nói được ba phút nữa một nút bấc thả trôi sẽ ở đâu?

## Mỗi chỗ một chỉ dẫn

Bác Lummane đã ghi lại những gì nút bấc chỉ. Gọi $x$ là khoảng cách đến tường phía tây, $y$ là khoảng cách đến tường phía nam, đều tính bằng mét. Số trong bảng cho biết cứ trôi một mét về phía đông thì nước dạt lên phía bắc mấy mét. Số âm nghĩa là nước dạt xuống phía nam.

| | $x=0$ | $x=1$ | $x=2$ | $x=3$ |
|---|---:|---:|---:|---:|
| $y=4$ | 4 | 3 | 2 | 1 |
| $y=3$ | 3 | 2 | 1 | 0 |
| $y=2$ | 2 | 1 | 0 | −1 |
| $y=1$ | 1 | 0 | −1 | −2 |
| $y=0$ | 0 | −1 | −2 | −3 |

Nhìn bảng một lúc là bạn cũng thấy: số nào cũng bằng $y$ trừ $x$. Bác Lummane đã thử cả những chỗ nằm xen giữa, và ở đó cũng vậy.

![Hình 1. Bồn nước nhìn từ trên xuống. Mỗi vạch ngắn là vạch trắng của một nút bấc buộc chỉ. Nước chảy từ trái sang phải.](figs/01-vi.svg)

"Thế thì dễ quá," Oliver nói. Cậu thả một nút bấc sát tường phía tây, ở $y=1{,}1$, còn Alice thả nút kia ở $y=0{,}9$. Hai nút cách nhau 20 xentimét. Oliver cởi mũ, đi vòng sang tấm lưới để hứng cả hai nút một lượt. Cậu còn tính trước chỗ đứng. Lúc đầu, cứ mỗi mét nước dạt lên phía bắc 1,1 mét, vậy ba mét là 3,3 mét, và nút của cậu sẽ đến nơi ở chỗ $1{,}1+3{,}3=4{,}4$. Cũng tính như thế, nút của Alice sẽ đến ở chỗ $0{,}9+2{,}7=3{,}6$. Một chiếc mũ là đủ.

Ba phút sau, một nút chui qua lưới ở mét thứ 6, nút kia ở mét thứ 2. Oliver đứng giữa, ở mét thứ 4, và chiếc mũ khô nguyên.

![Hình 2. Nét đứt: đường mà Oliver đoán theo mũi tên đầu tiên. Nét liền: đường đi thật của hai nút bấc. Đến cuối bồn chúng cách nhau khoảng 4 mét.](figs/02-vi.svg)

Cậu sai ở đâu? Cậu đã dùng mũi tên ở chỗ thả cho cả quãng đường. Nhưng đến chỗ nào nút bấc cũng hỏi lại hướng đi, vì sang chỗ khác thì đã có mũi tên khác. Trôi được một mét, nút của cậu ở khoảng 2,27, và chỉ dẫn ở đó là 1,27 chứ không còn là 1,1.

## Đường cong biết nghe lời

Từ Chương 7 ta đã biết độ dốc của đường cong chính là đạo hàm $y'$. Vậy cả trang ghi chép của bác Lummane gói lại thành một dòng:

$$y'=y-x.$$

Đây là một **phương trình vi phân**. Phương trình không nói $y$ bằng bao nhiêu. Phương trình nói $y$ thay đổi thế nào, ở từng chỗ mà nút bấc có thể đi qua. Bức tranh gồm tất cả các vạch nhỏ gọi là **trường hướng**. **Nghiệm** là một đường cong mà ở điểm nào cũng có đúng độ dốc được chỉ định. Trong bồn nước, đó là đường đi của một nút bấc thả trôi.

Có một đường cong trong tay, liệu ta kiểm tra được đó có phải là nghiệm không? Được, mà chẳng cần biết đường ấy từ đâu ra. Ta tính độ dốc của đường, tính độ dốc mà phương trình đòi ở cùng chỗ ấy, rồi so hai số. Bác Lummane đặt một cây gậy thẳng ngang bồn, lần đầu dọc theo $y=x+2$, lần sau dọc theo $y=x+1$. Cả hai lần, cây gậy có độ dốc 1 ở mọi điểm.

| Vị trí cây gậy | Độ dốc của gậy | Phương trình đòi, $y-x$ | Có nghe lời không? |
|---|---:|---:|---|
| $y=x+2$ | 1 | 2 | Không, sai ở mọi điểm |
| $y=x+1$ | 1 | 1 | Có, đúng ở mọi điểm |

Vậy nút bấc nào thả ở $y=1$ sẽ trôi dọc theo cây gậy thứ hai, thẳng băng, và đến nơi ở mét thứ 4. Thế còn hai nút bấc của Alice và Oliver? Ta đo xem chúng cách cây gậy ấy bao xa. Gọi khoảng cách ấy là $g$, nghĩa là $y=x+1+g$. Khi đó độ dốc của $y$ là $1+g'$. Phương trình đòi $y-x$, tức là $1+g$. Hai số phải bằng nhau, nên

$$g'=g.$$

Khoảng cách đến cây gậy lớn bao nhiêu thì lớn thêm nhanh bấy nhiêu. Ta đã quen một hàm số như thế, đó là vòi nước biết lớn lên ở Chương 16: độ dốc của $e^x$ lại chính là $e^x$. Hàm $Ce^x$ cũng vậy, với mỗi số $C$ cố định. Vậy những đường cong sau đây đều nghe lời:

$$y=x+1+Ce^x.$$

Ngoài chúng ra còn đường nào khác không? Hôm nay ta tạm tin là không, truyện sau sẽ chứng minh.

::: {.verse}
**Lời nút bấc**

| Hỏi tôi sẽ đến nơi đâu,
| Tôi đành chịu chết, lắc đầu mà trôi.
| Hỏi tôi ngay chỗ này thôi,
| Tôi xoay vạch trắng, trả lời được ngay.
| Hỏi thêm chỗ nọ, chỗ này,
| Nối bao vạch nhỏ, thành dây dẫn đường.
| Ai đi hỏi khắp cho tường,
| Sẽ hay bến cuối tôi nương chỗ nào.
:::

## Thả từ đâu?

Riêng phương trình thì chưa chọn ra một đường cong nào. Phương trình cho phép cả một họ đường cong, mỗi số $C$ một đường. Chỗ thả nút bấc mới là thứ quyết định, và chỗ ấy có tên là **giá trị ban đầu**. Tại $x=0$ ta có $e^0=1$, nên chỗ thả là $1+C$. Nút của Oliver thả ở 1,1 ứng với $C=0{,}1$, nút của Alice thả ở 0,9 ứng với $C=-0{,}1$. Số $e^3$ xấp xỉ 20,1, thế là 10 xentimét cách cây gậy lúc đầu đã thành khoảng 2 mét.

| Chỗ thả | $C$ | Sau 1 m | Sau 2 m | Ở tấm lưới |
|---:|---:|---:|---:|---:|
| 1,1 | 0,1 | 2,27 | 3,74 | 6,01 |
| 1,0 | 0 | 2 | 3 | 4 |
| 0,9 | −0,1 | 1,73 | 2,26 | 1,99 |

![Hình 3. Họ các nghiệm. Phía trên cây gậy thẳng, đường nào cũng lên mỗi lúc một dốc. Phía dưới, sớm hay muộn đường nào cũng quay xuống phía nam.](figs/03-vi.svg)

Cây gậy là đường chia nước. Thả phía trên thì bị đẩy lên bắc mỗi lúc một xa, thả phía dưới thì sớm muộn cũng quay về nam, chỉ thả đúng trên gậy mới ở lại đó. Vậy hai nút bấc chẳng hề đỏng đảnh, dù lúc đầu nằm sát nhau. Phương trình cùng với chỗ thả đã định sẵn cả hai đường đi. Bồn nước biết trước tương lai, có điều chỗ thả lệch một chút thì đến cuối bồn, chỗ lệch ấy phóng to gấp 20 lần.

Làm sao bác Lummane thấy được điều này mà không cần công thức nào? Bác không ngó từng nút một. Bác tìm những đường mà trên đó mọi nút bấc chỉ cùng một hướng. Ở đâu $y-x=0$, mọi vạch nằm ngang: đó là đường xiên $y=x$. Ở đâu $y-x=1$, mọi vạch có độ dốc 1, và vì chính đường ấy cũng có độ dốc 1 nên nước chảy dọc theo đường. Phía trên đường này, vạch nào cũng dốc hơn đường, nên không nút bấc nào rơi trở lại. Chỉ ba đường như thế là phác được cả bồn nước.

![Hình 4. Những đường cùng hướng. Trên mỗi đường xiên, mọi nút bấc chỉ một hướng. Trên đường màu cam, chúng chỉ dọc theo chính đường ấy.](figs/04-vi.svg)

## Cái máng không để ý đến bờ

Cạnh bồn nước có một cái máng nhỏ để rửa ủng, dài 1 mét, rộng 2 mét. Nút bấc trong máng giản dị hơn. Mọi nút cách đầu phía tây cùng một khoảng $x$ đều chỉ cùng một hướng, dù nằm gần bờ nào. Bác Lummane ghi: $y'=2x$.

Ở đây chỉ có quãng đường đã trôi là đáng kể, và bài này ta đã giải ở Chương 11. Ta tìm một hàm số có độ dốc $2x$. Có $x^2$, và đường nào có dạng $x^2+C$ cũng được. Lần này ta nói được vì sao không còn đường nào khác. Lấy hai nghiệm bất kỳ. Ở điểm nào chúng cũng có cùng độ dốc, nên hiệu của chúng có độ dốc 0 ở mọi điểm. Một đại lượng có độ dốc 0 trên cả một khoảng thì không thay đổi trên khoảng ấy (Chương 8). Vậy hiệu là một số cố định: mọi đường cong chỉ là một đường, đem dời đi.

![Hình 5. Cái máng. Nút bấc trong cùng một cột chỉ cùng một hướng, nên mọi đường cong là bản sao của một đường. Hai nút bấc giữ nguyên khoảng cách.](figs/05-vi.svg)

Trong máng, hai nút thả cách nhau 20 xentimét thì đến nơi vẫn cách nhau 20 xentimét. Ở đây chiếc mũ của Oliver dùng được. Còn trong bồn, chính đường đi lại có mặt ở vế phải của phương trình, và khó là ở đó: muốn biết nút bấc trôi thế nào, phải biết nút bấc đang ở đâu.

Phương trình như thế có ở khắp nơi, không riêng gì trong bồn nước. Nếu $x$ là thời gian và $y$ là khối lượng của một đống tuyết thì mỗi đường cong không còn là đường đi của nút bấc. Mỗi đường cong là một tương lai. Trời ấm ra lệnh cho đống tuyết ở từng lúc phải tan nhanh chừng nào, và phương trình giống như một tấm lưới nút bấc giăng trên mọi ngày sắp tới. Ta đặt khối lượng hôm nay vào mép trái rồi nhìn xem đi về đâu.

## Con đường đã đi

![Hình 6. Phương trình cho gì, chỗ thả thêm gì. Ba lối ra là ba lối của bồn nước.](figs/06-vi.svg)

Bác Lummane lấy bút chì vạch lên thành bồn một vạch, đúng giữa mũi ủng của bác và tấm lưới, và bảo ngày mai bác sẽ tới đó. Rồi bác chỉ lên sườn núi sau nhà. Ở đó có một đống tuyết, và so với buổi sáng thì đã bé đi. Đống to mỗi ngày mất nhiều, đống nhỏ mất ít. Nếu chính tuyết quyết định mình tan nhanh hay chậm thì bao giờ tuyết hết?

## Bí mật toán học

> **Phương trình vi phân.** Phương trình vi phân cấp một là một hệ thức $y'=f(x,y)$. Hàm số $f$ gán cho mỗi điểm $(x,y)$ một hệ số góc.
>
> **Nghiệm.** Nghiệm trên một khoảng là hàm số $y$ có đạo hàm, thỏa mãn $y'(x)=f\bigl(x,y(x)\bigr)$ với mọi $x$ thuộc khoảng ấy.
>
> **Bài toán giá trị ban đầu.** Tìm nghiệm có $y(x_0)=y_0$, với điểm xuất phát $(x_0,y_0)$ cho trước.
>
> **Khi vế phải không chứa $y$.** Nếu $g$ liên tục thì các nghiệm của $y'=g(x)$ trên một khoảng là các nguyên hàm của $g$. Có đúng một nghiệm nhận giá trị $y_0$ tại $x_0$:
> $$y(x)=y_0+\int_{x_0}^{x}g(s)\,ds.$$

Cách đọc các ký hiệu: $f(x,y)$ là một số phụ thuộc vào vị trí, với bồn nước thì số ấy là $y-x$. Trong $y'(x)=f(x,y(x))$, vế trái là hệ số góc mà đường cong có, vế phải là hệ số góc mà phương trình đòi tại đúng chỗ của đường cong. Cấp một nghĩa là chỉ có đạo hàm thứ nhất. Đến truyện 17.5 ta sẽ gặp đạo hàm cấp hai.

Kiểm tra cả họ chỉ mất một dòng: với $y=x+1+Ce^x$ thì $y'=1+Ce^x$, và $y-x$ cũng bằng $1+Ce^x$. Còn việc nghiệm nào của $y'=y-x$ cũng thuộc họ này thì suy ra từ truyện sau. Bởi vì nếu $y$ là một nghiệm thì $g=y-x-1$ thỏa mãn $g'=g$, và ở đó ta sẽ tìm ra mọi hàm số như thế.

Một nghiệm luôn đi kèm với một khoảng, và khoảng ấy có thể ngắn dù phương trình trông rất hiền. Hàm số $\tan x$ thỏa mãn $y'=1+y^2$ và xuất phát từ 0. Vậy mà hàm này vượt qua mọi giới hạn trước khi $x$ đến được $\frac{\pi}{2}\approx1{,}57$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương trình vi phân | Vạch trắng trên từng nút bấc | Nói một đại lượng thay đổi thế nào ở mỗi chỗ |
| Trường hướng | Cả bồn nước nhìn từ trên xuống | Thấy các tương lai trước khi tính |
| Nghiệm | Đường đi của một nút bấc thả trôi | Đường cong nghe lời ở mọi điểm |
| Phép kiểm tra | Cây gậy đặt ngang bồn | So độ dốc đang có với độ dốc phải có |
| Giá trị ban đầu | Chỗ thả nút bấc | Chọn một đường trong cả họ |
| Đường cùng hướng | Những hàng nút bấc xiên | Phác trường hướng bằng vài đường |

## Thử nghĩ xem

1. Alice thả một nút bấc ở $y=0{,}5$, sát tường phía tây. Lúc đầu nút trôi về hướng nào, và sau một mét thì ở đâu? Nút có đến được tấm lưới không?
2. Ở một bồn khác, phương trình là $y'=2y-2$. Có một nút bấc trôi thẳng về phía đông từ đầu đến cuối. Nút ấy được thả ở đâu? Và trong hai đường $y=1+e^x$ và $y=1+e^{2x}$, đường nào là nghiệm?
3. Oliver nói: "Biết đúng phương trình rồi thì đo chỗ thả sai một chút cũng chẳng hại gì." Cậu nói đúng cho bồn hay cho máng, và nơi kia khác ở điểm nào?

::: {.answers}
**Lời giải.** 1. Lúc đầu phương trình cho $0{,}5$, nên nút dạt một chút lên phía bắc. Ở đây $C=-0{,}5$, nên $y=x+1-0{,}5e^x$. Sau một mét, giá trị này khoảng $0{,}64$. Sau hai mét, công thức cho khoảng $-0{,}69$, tức là ở phía sau tường phía nam. Vậy nút đã chạm tường từ trước và không đến được tấm lưới. 2. Ở $y=1$, vì tại đó $2y-2=0$ với mọi $x$. Với $y=1+e^x$, hệ số góc là $e^x$ mà phương trình đòi $2e^x$, nên đường này sai. Với $y=1+e^{2x}$, hệ số góc là $2e^{2x}$, đúng bằng số phương trình đòi. 3. Đúng cho máng. Ở đó khoảng cách giữa hai nút không đổi, nên sai bao nhiêu lúc đầu thì cuối vẫn sai bấy nhiêu. Trong bồn, khoảng cách bị nhân với $e^x$, và sau 3 mét thì lớn gấp khoảng 20 lần.
:::

## Ghi chú lịch sử

**Đường cong chỉ biết qua tiếp tuyến.** Florimond de Beaune sinh năm 1601 ở Blois, có điền trang, từng học luật và làm toán vì thích. Trong một bài toán của ông, đường cong không được cho trước. Ông cho một tính chất của tiếp tuyến và hỏi đường cong ấy là đường nào. Cuối thế kỷ 17, người ta gọi loại bài này là "bài toán ngược của tiếp tuyến". Ngày 5 tháng 3 năm 1639, ông kể cho Marin Mersenne biết ông cần đến bài toán ấy để làm gì: ông muốn chứng minh rằng một sợi dây rung và một con lắc mất cùng một thời gian cho dao động nhỏ và dao động lớn. Các nhà viết tiểu sử cho rằng câu hỏi ấy đi trước thời đại năm mươi năm, vì khó mà phát biểu được nếu không có vi phân và tích phân.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Florimond de Beaune", MacTutor History of Mathematics, Đại học St Andrews.*
