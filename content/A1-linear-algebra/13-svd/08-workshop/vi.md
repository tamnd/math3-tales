---
title: Chủ nhật của anh điện báo viên
form: 2
quote: "Tôi vốn là chiếc áo tử tế, cho đến hôm có người muốn biết các giá trị kỳ dị của tôi."
by: "Chiếc áo thun cũ"
---

Được chứ. Đi dép lê trong nhà cũng làm được.

Sáng chủ nhật, anh điện báo viên dọn sạch bàn bếp. Anh bày ra cái kéo, cái cốc, cây bút, một túi đậu khô và một chiếc áo thun cũ chẳng còn ai thương tiếc. Rồi anh lập cho mỗi thí nghiệm một tờ mẫu, có đánh số, có ghi giờ, vì xưa nay anh làm việc gì cũng thế.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: chữ thập nào vẫn vuông?

Cho một hình tròn vào cỗ máy bốn con số, ta nhận được hình elip. Nếu trên hình tròn có vẽ một chữ thập vuông góc thì khi đi ra, chữ thập thường bị xiên. Nhưng có một chữ thập ra rồi vẫn vuông, và hai cánh khi ấy chính là nửa chiều dài và nửa chiều rộng của elip. Đó là chữ thập đặc biệt, còn độ dài hai cánh là hai giá trị kỳ dị. Bạn hãy tìm chữ thập ấy.

::: {.play #cross-turner}
![](figs/01-vi.svg)

**Xoay chữ thập.** Hãy xoay chữ thập trên hình tròn cho đến khi góc đi ra rộng đúng 90 độ. Trước khi xoay, thử đoán xem phải xoay ít hay nhiều. Khi nào thấy đã vuông thì bấm nút, rồi đọc độ dài hai cánh. Trong bốn cỗ máy có một cỗ sẽ làm bạn bất ngờ.

Làm trên giấy: bốn cỗ máy là máy $\begin{pmatrix}3&0\\4&5\end{pmatrix}$, máy $\begin{pmatrix}1&1\\0&1\end{pmatrix}$, máy $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ và máy $\begin{pmatrix}1&2\\3&1\end{pmatrix}$. Hình trên vẽ máy thứ nhất, với chữ thập xoay 20 độ. Máy này đưa mũi tên $(x;\,y)$ đến $(3x;\,4x+5y)$. Lần lượt cho ba chữ thập đi qua: $(1;\,0)$ và $(0;\,1)$, rồi $(0{,}8;\,0{,}6)$ và $(-0{,}6;\,0{,}8)$, sau cùng là $(0{,}6;\,0{,}8)$ và $(-0{,}8;\,0{,}6)$. Với hai mũi tên đi ra, nhân hai số thứ nhất với nhau, nhân hai số thứ hai với nhau rồi cộng lại. Đó là phép thử góc vuông ở chương 10. Bạn sẽ được $20$, rồi $5{,}6$, rồi $-5{,}6$. Lớn hơn 0 là góc còn hẹp, nhỏ hơn 0 là góc đã quá rộng, đúng bằng 0 là vuông. Vậy chỗ vuông nằm giữa hai chữ thập sau. Ở đâu nhỉ? Tìm xong, hãy thử ba máy còn lại theo cùng cách ấy.
:::

Anh điện báo viên ghi: *20, hẹp. 5,6, vẫn hẹp. −5,6, rộng quá.* Con số ấy thay đổi từ từ chứ không nhảy cóc, nên ở giữa hai chữ thập sau thế nào cũng có lúc bằng 0. Đây không phải chuyện may rủi. Xoay hết một góc vuông thì chữ thập lại nằm đúng chỗ cũ, chỉ có một cánh quay ngược, và con số từ $20$ thành $-20$. Với mọi cỗ máy bốn con số, cứ xoay một góc vuông là con số này đổi dấu. Nếu ban đầu con số chưa bằng 0 thì muốn đổi dấu phải đi qua 0.

### Thí nghiệm thứ hai: chiếc áo thun

Thí nghiệm này chỉ cần đồ trong bếp, chiếc áo cũ, và thêm một người chịu kéo giúp.

1. Trải phẳng chiếc áo, úp cái cốc vào giữa rồi vẽ một vòng tròn quanh miệng cốc.
2. Vẽ qua tâm một chữ thập dọc theo sợi vải. Lấy bút màu khác vẽ chữ thập thứ hai, xoay đi nửa góc vuông. Trong hình, chữ thập thứ nhất màu cam, chữ thập thứ hai màu xanh.
3. Một người kéo sang trái, một người kéo sang phải. Nhìn cả hai chữ thập.
4. Thả ra, rồi kéo chéo, dọc theo một cánh của chữ thập thứ hai. Nhìn lại lần nữa.

![Hình 1. Vòng tròn trên áo với hai chữ thập, rồi khi áo bị kéo sang hai bên, rồi khi áo bị kéo chéo. Mỗi cách kéo giữ vuông một chữ thập khác nhau.](figs/02-vi.svg)

Khi kéo sang hai bên, chữ thập dọc theo sợi vải vẫn vuông, còn chữ thập chéo thì khép lại như cái kéo. Khi kéo chéo thì ngược lại. Vậy chỉ nhìn chiếc áo thì chưa biết chữ thập nào là đặc biệt, còn phải biết sẽ kéo thế nào. (Với áo thật, chữ thập xanh khi kéo chéo có thể hơi lệch khỏi góc vuông, vì vải không giãn đều theo mọi hướng.)

Bây giờ cứ giữ nguyên áo đang căng mà đo hình elip. Miệng cốc của anh điện báo viên rộng $6$ xăng-ti-mét, elip của anh dài $9$, rộng $5$. Vậy hai giá trị kỳ dị là $9/6=1{,}5$ và $5/6$, khoảng $0{,}83$. Số thứ hai nhỏ hơn 1, dù chẳng ai ép chiếc áo lại. Vải kéo chiều này thì tự co chiều kia.

Rồi hai người cùng bước vòng quanh bàn vài bước, tay vẫn giữ căng. Elip xoay theo, còn dài và rộng vẫn y nguyên.

Nhờ thế ta tách được lần kéo chéo ra từng bước. Thả tay, xoay cả chiếc áo đi nửa góc vuông, sao cho một cánh của chữ thập xanh chỉ về phía hai người. Bây giờ hai người kéo sang hai bên. Rồi tay vẫn giữ căng, họ bước vòng quanh bàn, đi ngược lại đúng nửa góc vuông. Chiếc áo nằm y như thể được kéo chéo từ đầu. Xoay, kéo, xoay: đó là máy đầu, máy giữa và máy cuối của truyện 13.2, và hai người vừa làm thay cả ba.

Nếu kéo mạnh quá, hoặc vẽ vòng tròn sát mép áo, bạn sẽ được một quả chanh nhọn hai đầu chứ không phải elip. Khi ấy chiếc áo không còn giống cỗ máy bốn con số nữa. Cỗ máy như thế kéo chỗ nào cũng như chỗ nào, còn áo thun thì chỉ ở khoảng giữa mới được vậy, mà cũng chỉ khi kéo vừa tay.

### Thí nghiệm thứ ba: ghép chữ bằng hạt đậu

Một mảnh của bảng số gồm một dải bên trái và một dải phía trên. Nếu trên hai dải chỉ có số 0 và số 1 thì ta xếp được bằng hạt đậu. Ô nào có số 1 ở đầu hàng bên trái và cũng có số 1 ở đầu cột phía trên thì đặt một hạt. Các ô khác để trống. Muốn ghép một chữ cái thì cần mấy mảnh?

::: {.play #letter-beans}
![](figs/03-vi.svg)

**Chữ bằng hạt đậu.** Bấm vào các số trên hai dải rồi đặt đậu. Hãy ghép cho xong chữ cái bằng thật ít mảnh, và đừng để ô nào có hai hạt. Trước khi đọc tiếp, hãy đoán xem trong bốn chữ L, H, X, N, chữ nào tốn nhiều mảnh nhất.

Làm trên giấy: kẻ một bảng năm hàng năm cột, cắt những dải giấy năm ô cho bên trái và phía trên. Ghi 0 hoặc 1 vào từng ô. Đặt đậu cho một mảnh, đổi dải giấy, rồi đặt tiếp mảnh sau.
:::

Ở đây mỗi hàng năm ô được viết bằng năm chữ số, số 1 là có đậu, số 0 là ô trống.

| Chữ | Các kiểu hàng | Số mảnh cần |
|---|---|---|
| L | 1 0 0 0 0 và 1 1 1 1 1 | 2 |
| H | 1 0 0 0 1 và 1 1 1 1 1 | 2 |
| X | 1 0 0 0 1 và 0 1 0 1 0 và 0 0 1 0 0 | 3 |
| N | 1 0 0 0 1 và 1 1 0 0 1 và 1 0 1 0 1 và 1 0 0 1 1 | 4 |

![Hình 2. Chữ H ghép từ hai mảnh. Mảnh đầu là hai nét đứng, mảnh sau là nét ngang ở giữa.](figs/04-vi.svg)

Trong một mảnh, mỗi hàng hoặc giống hệt dải phía trên, hoặc để trống. Với hai mảnh, hàng nào cũng pha trộn từ hai dải phía trên ấy mà ra. Nhưng chữ X có ba kiểu hàng, không kiểu nào pha trộn được từ hai kiểu kia. Hai dải thì không sinh ra được ba hàng như thế (chương 4), nên hai mảnh không đủ. Với bốn chữ này, số mảnh đậu ít nhất chính là hạng, và cũng có đúng ngần ấy giá trị kỳ dị khác 0.

Không phải bảng nào cũng vậy, vì đậu chỉ thêm vào được chứ không trừ đi được. Hãy xếp bảng có bốn hàng 1 1 0 0, rồi 0 0 1 1, rồi 1 0 1 0, rồi 0 1 0 1. Hàng cuối bằng hàng một cộng hàng hai trừ hàng ba, nên hạng là $3$. Thế nhưng mỗi mảnh chỉ đặt được nhiều nhất hai trong tám hạt đậu, hơn nữa là có hạt rơi vào ô phải để trống. Vì vậy bảng này cần bốn mảnh.

Phân tích giá trị kỳ dị thì bao giờ cũng chỉ cần số mảnh bằng hạng. Phân tích ấy chọn những dải vuông góc với nhau và xếp mảnh nặng nhất lên đầu. Muốn vậy, trên dải phải có số thập phân, có cả số âm, nên không xếp bằng đậu được.

Anh điện báo viên xếp tên mình bằng đậu. Hết mười một mảnh, và anh thấy thế là đắt.

## Câu đố

1. Một cỗ máy có hai hàng $(2;\,0)$ và $(0;\,5)$. Cho hình tròn bán kính $1$ đi vào. Elip dài bao nhiêu, rộng bao nhiêu, và các giá trị kỳ dị là gì?
2. Cỗ máy có hai hàng $(0;\,-3)$ và $(3;\,0)$ không giữ nguyên hướng của mũi tên nào cả. Cỗ máy ấy có giá trị kỳ dị không?
3. Cỗ máy có hai hàng $(1;\,1)$ và $(1;\,1)$ biến hình tròn thành hình gì? Mũi tên nào vào máy ấy thì thành 0?
4. Một cỗ máy có hai giá trị kỳ dị $6$ và $2$. Mũi tên dài $1$ có thể thành dài bao nhiêu? Hình vuông diện tích $1$ thành hình có diện tích bao nhiêu? Đi ngược trở về thì sai số tương đối có thể lớn gấp mấy?
5. Máy ép nhân số thứ nhất với $4$ và biến số thứ hai thành 0. Có người mang đến $(8;\,3)$, hỏi lúc đầu đã cho vào cái gì. Giả nghịch đảo trả lời thế nào, và lệch bao nhiêu?
6. Một bảng số có các giá trị kỳ dị $8$, $3$ và $1$. Bạn giữ lại một mảnh. Lực kéo lớn nhất của sai số là bao nhiêu, chuẩn Frobenius của sai số là bao nhiêu? Nếu giữ hai mảnh thì sao?
7. Oliver muốn gửi một bảng $30$ hàng, $40$ cột bằng hai mươi mảnh cho đỡ tốn số. Bạn sẽ nói gì với cậu?
8. Viết chữ E và chữ Z vào bảng năm hàng năm cột, chữ E có ba nét ngang và một nét đứng, chữ Z có hai nét ngang và một nét chéo. Chữ nào cần nhiều mảnh hơn?
9. Viết các hàng của một bảng số thành các cột thì được bảng chuyển vị. Vì sao hai bảng có cùng các giá trị kỳ dị? Hãy nghĩ đến ba cỗ máy.
10. Hai cỗ máy đứng nối tiếp nhau. Lực kéo lớn nhất của máy trước là $3$, của máy sau là $4$. Lực kéo lớn nhất của cả hai máy có phải là $12$ không?

::: {.answers}
**Lời giải.**

1. Elip cao $10$, rộng $4$. Các giá trị kỳ dị là $5$ và $2$, số lớn viết trước. Đó là nửa chiều dài và nửa chiều rộng.
2. Có, là $3$ và $3$. Cỗ máy xoay một góc vuông và kéo giãn mọi thứ gấp $3$, nên elip là hình tròn.
3. Thành một đoạn thẳng không có bề rộng, từ $(-\sqrt2;\,-\sqrt2)$ đến $(\sqrt2;\,\sqrt2)$, dài $4$. Các giá trị kỳ dị là $2$ và $0$. Mọi mũi tên nằm dọc theo $(1;\,-1)$ đều thành 0.
4. Dài nhất là $6$. Diện tích là $6\cdot2=12$. Sai số tương đối có thể lớn gấp ba, vì số điều kiện là $6/2=3$.
5. Câu trả lời là $(2;\,0)$. Từ đó máy ép làm ra $(8;\,0)$, cách $(8;\,3)$ một đoạn $3$. Không có gì đến gần hơn được, và trong mọi mũi tên cũng cho kết quả gần như thế thì $(2;\,0)$ ngắn nhất.
6. Giữ một mảnh thì lực kéo lớn nhất của sai số là $3$, chuẩn Frobenius của sai số là $\sqrt{3^2+1^2}\approx3{,}16$. Giữ hai mảnh thì cả hai đều bằng $1$.
7. Bảo cậu rằng làm thế chẳng đỡ tốn chút nào. Một mảnh tốn $30+40+1=71$ số, hai mươi mảnh tốn $1420$ số, mà cả bảng chỉ có $1200$. Nhiều nhất $16$ mảnh thì còn có lợi.
8. Chữ Z. Chữ E có hai kiểu hàng, 1 1 1 1 1 và 1 0 0 0 0, nên cần hai mảnh. Chữ Z có bốn kiểu, 1 1 1 1 1, 0 0 0 1 0, 0 0 1 0 0 và 0 1 0 0 0, không kiểu nào pha trộn được từ các kiểu kia, nên cần bốn mảnh. Nét chéo tốn kém, y như sợi dây diều.
9. Từ $A=U\Sigma V^{\mathsf T}$ suy ra $A^{\mathsf T}=V\Sigma^{\mathsf T}U^{\mathsf T}$. Hai máy xoay đổi chỗ cho nhau, còn máy ở giữa vẫn kéo như cũ.
10. Không phải lúc nào cũng thế. Lực kéo ấy không bao giờ quá $12$, vì mũi tên dài $1$ qua máy trước dài nhất là $3$, qua máy sau dài nhất là $12$. Nhưng chỉ đạt $12$ khi máy trước đưa mũi tên dài nhất vào đúng hướng mà máy sau kéo mạnh nhất. Nếu máy trước là máy $\begin{pmatrix}3&0\\0&1\end{pmatrix}$, máy sau là máy $\begin{pmatrix}1&0\\0&4\end{pmatrix}$ thì lực kéo lớn nhất của cả hai máy chỉ là $4$.

**Xoay chữ thập.** Chữ thập đặc biệt phải xoay bấy nhiêu, và khi đi ra hai cánh dài bấy nhiêu:

| Máy | Góc xoay | Hai cánh |
|---|---|---|
| $\begin{pmatrix}3&0\\4&5\end{pmatrix}$ | $45$ độ | $6{,}71$ và $2{,}24$ |
| $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | khoảng $58{,}3$ độ | $1{,}62$ và $0{,}62$ |
| $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ | bao nhiêu cũng được | $2$ và $2$ |
| $\begin{pmatrix}1&2\\3&1\end{pmatrix}$ | khoảng $31{,}7$ độ | $3{,}62$ và $1{,}38$ |

Chỗ bất ngờ là máy thứ ba. Máy này chỉ xoay và phóng to gấp đôi, nên chữ thập nào cũng vẫn vuông.

**Chữ bằng hạt đậu.** Dải bên trái viết trước, dải phía trên viết sau.

- L: 1 1 1 1 1 với 1 0 0 0 0, rồi 0 0 0 0 1 với 0 1 1 1 1.
- H: như trong Hình 2.
- X: 1 0 0 0 1 với 1 0 0 0 1, rồi 0 1 0 1 0 với 0 1 0 1 0, rồi 0 0 1 0 0 với 0 0 1 0 0.
- N: 1 1 1 1 1 với 1 0 0 0 1. Rồi 0 1 0 0 0, rồi 0 0 1 0 0, rồi 0 0 0 1 0, mỗi dải đi với một dải y hệt ở phía trên.
:::

## Sổ tay của cả chương

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cỗ máy biến hình tròn thành elip (13.1) | Ổ bánh dài ngoẵng | Nhìn một lần là thấy cả cỗ máy |
| Có một chữ thập vẫn vuông (13.1) | Hẹp quá, vừa đúng, rộng quá | Tìm các trục và các giá trị kỳ dị |
| $A=U\Sigma V^{\mathsf T}$ (13.2) | Xoay, kéo, xoay | Dựng mọi cỗ máy từ những phần đơn giản |
| Hạng và bốn không gian (13.3) | Chiếc ô đứng thành số 0 | Biết cái gì mất đi, cái gì không bao giờ tới được |
| Ba chuẩn (13.4) | Một mũi tên, mọi con số, mọi nhạc công | Nói cỗ máy mạnh đến đâu, tùy theo câu hỏi |
| Số điều kiện (13.4) | Bản nhạc vẫn nhỏ, nốt lệch vang to | Biết một sai số nhỏ có thể lớn đến đâu |
| Giả nghịch đảo (13.5) | Cái đĩa quay về vẫn là cái đĩa | Về được đến đâu thì về, rồi dừng |
| $k$ mảnh đầu tiên (13.6) | Thung lũng thành bốn khối | Giữ bản tóm tắt tốt nhất của một bảng số |
| Điều phép đo không thấy (13.6, 13.7) | Cái ao và con diều | Hỏi xem bảng số dùng để làm gì |

::: {.verse}
**Lời ba cỗ máy**

| Xoay cho đúng hướng, kéo ra,
| Xoay thêm lần nữa, thế là đủ ba.
| Hướng nào đã mất thì qua,
| Ngược đường trở lại vẫn là số không.
| Mảnh nào nhẹ, bỏ cũng xong,
| Miễn là nhìn kỹ bên trong có gì.
:::

## Cánh cửa tiếp theo

Buổi tối, anh điện báo viên gom đậu lại thì thấy trong túi áo có một trang giấy không phải của mình. Chắc hôm cô Eleanor đặt tấm ảnh lên quầy, tờ giấy đã lẫn vào xấp mẫu điện. Đó là một trang trong cuốn sổ của bà Margaret, người có khu vườn bên kia cây cầu hẹp, bông diên vĩ nào nở bà cũng ra đo. Mỗi bông hoa bà ghi bốn con số.

Có một số thì bông hoa là một chấm trên cây thước. Có hai số thì là một chấm trên tờ giấy. Có ba số thì bông hoa lơ lửng đâu đó trong phòng. Anh điện báo viên đi tìm chỗ cho con số thứ tư. Anh tìm cả dưới gầm bàn. Ba cỗ máy có vẽ được bản đồ của một khu vườn bốn chiều không?
