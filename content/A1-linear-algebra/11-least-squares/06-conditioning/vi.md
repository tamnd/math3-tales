---
title: Con số nhỏ gây ra sai lầm lớn
form: 2
quote: "Tái bút: có một con số tôi viết hụt mất một phần nghìn. Phiền ông dời cái hố sang phía tây bắc hơn một cây số."
by: "Người bạn cẩn thận của bác Henry, trang hai"
---

Lá thư từ bên kia núi chỉ rõ phải đào ở đâu. Ba mươi năm trước, ngày khánh thành đài thiên văn, bác Henry cùng một người bạn đã chôn một cái bánh sinh nhật đựng trong hộp thiếc, hẹn nhau đúng hôm nay sẽ đào lên ăn. Chỗ chôn có cắm một cây sào. Cây sào đổ từ lâu, còn bác Henry thì quên mất chỗ. May mà ngay mùa hè năm ấy người bạn dọn sang một ngôi nhà cách đó mười cây số, và từ đấy ông đã ngắm lại cây sào. Ông là người cẩn thận nên ngắm hai lần, một lần từ ban công, một lần từ cửa sổ bếp. Mỗi lần ngắm cho một đường thẳng trên bản đồ. Hai đường cắt nhau ở đâu thì ở đó có bánh.

Gọi $x$ là số ki-lô-mét tính từ cửa đài thiên văn sang phía đông, $y$ là số ki-lô-mét lên phía bắc. Hai đường thẳng trong thư là:

$$\begin{aligned}x+y&=2\\x+1{,}001\,y&=2{,}001\end{aligned}$$

Cô bé Alice lấy phương trình thứ hai trừ phương trình thứ nhất. Còn lại $0{,}001\,y=0{,}001$, vậy $y=1$ và $x=1$. Cô chưa kịp đặt bút chì xuống thì Oliver đã vác xẻng ra khỏi cửa.

Khi mọi người mang trang thứ hai của lá thư tới nơi, cậu đang đứng dưới hố sâu ngang thắt lưng. Trang ấy viết rằng lúc ở trong bếp, ông bạn đứng bên cánh cửa sổ trái chứ không phải cánh phải, nên con số cuối cùng phải là $2{,}002$. Oliver tính lại ngay trên cán xẻng. $0{,}001\,y=0{,}002$, vậy $y=2$ và $x=0$. Một con số tăng thêm $0{,}001$, thế mà cái bánh dời đi $1{,}4$ cây số.

![Hình 1. Bản đồ với hai đáp số. Hai đường ngắm sát nhau đến mức trông như một.](figs/01-vi.svg)

Không ai tính sai chỗ nào. Vậy $1{,}4$ cây số ấy ở đâu ra?

## Ngắm hai lần từ một ngôi nhà

Oliver đổ lỗi cho phép tính trước, rồi đổ lỗi cho cái xẻng. Cậu vẫn nghĩ số liệu thay đổi ít thì đáp số cũng thay đổi ít. Có ai làm hỏng nồi canh chỉ vì lỡ tay thêm một hạt muối đâu.

Thường thì đúng như vậy. Nhưng hãy xem hai đường thẳng kia từ đâu mà có. Ban công cách cửa sổ bếp năm mét, còn cây sào cách nhà tới mười cây số. Vì thế hai đường ngắm gần như cùng một hướng, góc giữa chúng chỉ có $0{,}03$ độ. Đổi sang cánh cửa sổ bên kia, đường thứ hai dịch ngang $70$ xen-ti-mét. Hai đường như thế chỉ cần xê ra một chút là giao điểm trượt dọc theo chúng hơn một cây số. Giá hai đường vuông góc với nhau thì cũng xê dịch chừng ấy, giao điểm chỉ dời đúng $70$ xen-ti-mét.

![Hình 2. Hai lần xê dịch như nhau. Bên trái giao điểm chạy mất, bên phải thì hầu như đứng yên.](figs/02-vi.svg)

Phương trình thứ hai nói gần y như phương trình thứ nhất. Ông bạn ngắm hai lần, nhưng lần sau chẳng biết thêm được bao nhiêu. Viết gọn lại, đây là bài toán $A\mathbf x=\mathbf b$, trong đó $\mathbf x$ là chỗ chôn bánh, còn $\mathbf b$ gồm hai con số ở vế phải:

$$A=\begin{bmatrix}1&1\\1&1{,}001\end{bmatrix},\qquad \mathbf b=\begin{bmatrix}2\\2{,}001\end{bmatrix}$$

Hai hàng của $A$ gần như song song, hai cột cũng thế. Một bài toán mà sai số nhỏ trong số liệu có thể thành sai số lớn trong đáp số được gọi là bài toán có **điều kiện xấu**. Chữ "xấu" ở đây chê bài toán, không chê người giải.

Ở trường, muốn thử lại thì ta thế đáp số vào phương trình. Alice làm thế với năm chỗ nằm dọc theo đường ngắm, dùng các con số ở trang thư thứ nhất.

| Chỗ $(x;y)$ | (3; −1) | (2; 0) | (1; 1) | (0; 2) | (−1; 3) |
|---|---:|---:|---:|---:|---:|
| Phần dư của $x+y=2$ | 0 | 0 | 0 | 0 | 0 |
| Phần dư của $x+1{,}001y=2{,}001$ | 0,002 | 0,001 | 0 | −0,001 | −0,002 |

Chỗ đầu cách chỗ cuối gần sáu cây số, vậy mà chỗ nào cũng chỉ lệch nhiều nhất hai phần nghìn. Vậy phần dư nhỏ chỉ chứng tỏ rằng chỗ ấy khớp với lá thư. Với một bài toán như thế này, cái bánh vẫn có thể ở cách đấy mấy cây số.

## Miếng bột và sợi mì

Từ sáng sớm trong bếp đã làm bánh cho bữa tiệc, và còn thừa ít bột. Giáo sư Abel cho người mang lên. Ông hỏi: bài toán xấu đến mức nào, liệu có thể nói gọn bằng một con số?

Đọc thư là đi từ lá thư tới chỗ chôn. Ma trận $A$ thì đi chiều ngược lại. Giả sử cái bánh nằm ở $(0;1)$, cách cửa một cây số về phía bắc. Khi ấy lá thư phải ghi $0+1=1$ và $0+1{,}001\cdot1=1{,}001$. Vậy $A$ nhận chỗ $(0;1)$ và trả ra lá thư $(1;\ 1{,}001)$. Còn chỗ $(1;0)$ thì ra lá thư $(1;1)$. Hai chỗ cách xa nhau, mà hai lá thư thì gần như một.

Ông ấn bột thành một miếng tròn. Miếng tròn ấy gồm tất cả những chỗ cách đài thiên văn không quá một cây số. Mỗi chỗ có một lá thư gồm hai con số, và hai con số ấy lại chấm được thành một điểm trên tấm bản đồ thứ hai. Thế là mỗi điểm của miếng bột sang bản đồ mới thành một điểm khác, và cả miếng tròn bị kéo thành một dải vừa dài vừa mảnh. Giáo sư Abel cầm cây cán bột làm ra đúng hình ấy: một sợi mì dài bốn cây số, rộng một mét.

Như vậy $A$ kéo một phương dài ra gấp $2{,}0005$ lần và ép một phương khác chỉ còn $0{,}0005$ lần. Có thể thử bằng hai chỗ. Mũi tên chỉ chỗ $(1;1)$ dài $1{,}414$, còn lá thư của nó, $(2;\ 2{,}001)$, dài $2{,}829$, tức là gấp khoảng $2{,}0005$ lần. Mũi tên chỉ chỗ $(-1{,}0005;\ 1)$ dài gần bằng thế, nhưng lá thư của nó là $(-0{,}0005;\ 0{,}0005)$, chỉ dài $0{,}0007$. Vì sao không phương nào bị kéo nhiều hơn hay bị ép nhiều hơn hai phương này thì đến chương 13 sẽ rõ. Độ giãn lớn nhất ký hiệu là $\sigma_{\max}$, nhỏ nhất là $\sigma_{\min}$; $\sigma$ là chữ s của người Hy Lạp, đọc là "xích-ma". Tỉ số của hai độ giãn gọi là **số điều kiện** của $A$, viết bằng chữ $\kappa$, đọc là "kap-pa":

$$\kappa(A)=\frac{\sigma_{\max}}{\sigma_{\min}}\approx4002$$

![Hình 3. Ma trận làm gì với một miếng bột tròn. Sợi mì của lá thư còn mảnh hơn mọi nét vẽ trong hình này.](figs/03-vi.svg)

Vì sao lại lấy tỉ số ấy? Hãy nhìn lại buổi sáng của Oliver. Lá thư là mũi tên $(2;\ 2{,}001)$, dài $2{,}829$, và trang thứ hai sửa đi $0{,}001$. Đem so với cả lá thư, đó là một phần $2829$. Chỗ chôn là mũi tên $(1;1)$, dài $1{,}414$, và chỗ ấy dời đi $1{,}414$, tức là bằng cả chiều dài của mình. Vậy nếu tính theo tỉ lệ, sai số đã lớn lên $2829$ lần.

Con số ấy có thể lớn tới đâu? Đọc thư tức là đứng ở một điểm trên sợi mì mà lần về miếng bột ban đầu. Trên đường về, bề rộng một mét được kéo ra thành hai cây số, và sai số trong thư cũng bị kéo theo, nhiều nhất là $1/\sigma_{\min}$ lần, tức khoảng $2000$ lần. Còn lá thư thì dài nhiều nhất gấp $\sigma_{\max}$ lần chỗ chôn, tức khoảng hai lần. Hai lần $2000$ là chừng $4000$, và tính cho đúng thì đó là tỉ số $\sigma_{\max}/\sigma_{\min}=\kappa(A)$. Tính theo tỉ lệ, sai số lớn lên nhiều nhất là bấy nhiêu lần. Viết bằng ký hiệu:

$$\frac{\lVert\Delta\mathbf x\rVert}{\lVert\mathbf x\rVert}\le\kappa(A)\,\frac{\lVert\Delta\mathbf b\rVert}{\lVert\mathbf b\rVert}$$

Hai vạch đứng chỉ độ dài, còn $\Delta$, đọc là "đen-ta", nghĩa là "phần thay đổi của". Đừng quên dấu $\le$: $\kappa$ ứng với trường hợp xấu nhất, mà trường hợp xấu nhất không phải lúc nào cũng xảy ra. Dưới đây là ba cách sửa lá thư. Mỗi con số chỉ thay đổi $0{,}001$, hoặc giữ nguyên:

| Sửa hai con số | Chỗ chôn thành | Dời đi | Tỉ lệ sai lệch gấp mấy lần |
|---|---:|---:|---:|
| $+0{,}001$ và $+0{,}001$ | $(1{,}001;\ 1)$ | 1 m | 1,4 |
| $0$ và $+0{,}001$ | $(0;\ 2)$ | 1,4 km | 2829 |
| $-0{,}001$ và $+0{,}001$ | $(-1{,}001;\ 3)$ | 2,8 km | 4002 |

Nếu hai đường cùng bị đẩy về một phía thì giao điểm đi theo chúng. Giao điểm chỉ chạy mất khi hai đường bị đẩy ngược nhau, tức là theo bề ngang của sợi mì.

Số điều kiện tốt nhất là $1$. Khi đó mọi phương giãn đều như nhau, bột tròn vẫn cứ tròn. Còn nếu các cột phụ thuộc tuyến tính thì sợi mì không có bề rộng nào, và chẳng ai lần ngược về được. Đó là con mèo không bao giờ chịu ra khỏi giỏ. Có người sẽ trông vào định thức ở chương 7 để đoán bệnh, vì ở đây định thức chỉ có $0{,}001$. Nhưng nhân cả hai phương trình với một nghìn thì định thức thành $1000$, mà hai đường vẫn cắt nhau ở chỗ cũ và mối nguy vẫn y nguyên. Trong tỉ số $\kappa$, những thừa số như thế tự triệt tiêu.

Muốn ước lượng nhanh, hãy đếm các chữ số $0$. Số điều kiện $1000$ có thể làm mất ba chữ số đáng tin, số điều kiện $4002$ thì mất từ ba đến bốn. Các con số trong thư chỉ có bốn chữ số. Vậy trong đáp số khó còn chữ số nào tin được, và vì thế cái hố của Oliver trống không.

## Tại câu hỏi hay tại cách tính?

Những ma trận nhiều hàng cũng có độ giãn lớn nhất và nhỏ nhất, nên bài toán bình phương tối thiểu cũng gặp cảnh ấy, lại còn gặp thêm một cảnh nữa. Phương trình chuẩn dùng $A^{\mathsf T}A$, tức là cán hai lượt, lượt đầu bằng $A$, lượt sau bằng $A^{\mathsf T}$, và lượt sau lại ép đúng cái phương đã bị ép. Các độ giãn đều bị bình phương, cho nên

$$\kappa(A^{\mathsf T}A)=\kappa(A)^2$$

Số điều kiện $1000$ thành một triệu. Đáng lẽ chỉ có nguy cơ mất ba chữ số thì nay là sáu. Vì vậy mà chiếc máy của bác Henry thè lưỡi khi gặp $A^{\mathsf T}A$. Cách tính theo $A=QR$ làm việc với chính các cột, nên không sinh ra bình phương ấy. Máy tính giữ được khoảng mười sáu chữ số. Nếu số điều kiện là một trăm triệu thì $QR$ có thể mất tám chữ số, còn phương trình chuẩn có thể mất sạch.

![Hình 4. Máy tính giữ được khoảng mười sáu chữ số. Những ô màu cam là phần có thể mất.](figs/04-vi.svg)

Oliver đòi giải lại lá thư bằng $QR$ ngay lập tức. Nhưng cách mọi người vừa giải có sai gì đâu. Nếu ông bạn không biết mình đã đứng bên cánh cửa sổ nào, thì tính cẩn thận nhất đời cũng không cứu được. Phải tách riêng hai chuyện:

| | Câu hỏi | Cách tính |
|---|---|---|
| Tên gọi | điều kiện của bài toán | tính ổn định của thuật toán |
| Điều cần hỏi | Nếu tính không sai chút nào thì sai số của số liệu gây ra gì? | Việc làm tròn khi tính làm hỏng thêm bao nhiêu? |
| Ví dụ xấu | hai lần ngắm từ một ngôi nhà | hai ổ bánh mì trong $A^{\mathsf T}A$ |
| Cách chữa | đo thêm thứ khác | đổi cách tính, dùng $QR$ |

## Ngắm từ phía bên hông

Đến trưa đã có cái hố thứ hai, ở chỗ $(0;2)$, cũng rỗng như cái đầu tiên. Vậy chữa bài toán xấu bằng cách nào?

Đôi khi chữa rất dễ. Nếu $x$ tính bằng ki-lô-mét mà $y$ lại tính bằng mi-li-mét thì cột này dài gấp một triệu lần cột kia. Mà hai cột chính là những gì $A$ làm ra từ hai mũi tên $(1;0)$ và $(0;1)$, cả hai đều dài $1$. Vậy phương này bị kéo gấp một triệu lần phương kia, và $\kappa$ ít nhất cũng là một triệu, dù hai đường cắt nhau đẹp đến đâu. Khi ấy chỉ cần chọn lại đơn vị. Nhưng trong thư cả hai đã cùng là ki-lô-mét. Tính thêm nhiều chữ số thập phân cũng vô ích, còn đứng ở gian bếp cũ mà ngắm thêm thì cũng chẳng biết thêm bao nhiêu. Phải ngắm từ một nơi khác.

Alice đi tới cối xay, vì cối xay nằm chếch hẳn sang một bên. Bà chủ cối xay còn nhớ rõ hôm ấy. Bà đang phơi chăn, và từ chỗ dây phơi nhìn ra, cây sào đứng ngay trước tháp nhà thờ. Cối xay và tháp nhà thờ đều có trên bản đồ, đường thẳng nối chúng là $-x+y=1$. Đường này gần như vuông góc với hai đường kia.

![Hình 5. Đường thứ ba đến từ bên hông, cắt hai đường kia ở chính giữa hai cái hố của Oliver.](figs/05-vi.svg)

Bây giờ có ba phương trình cho hai ẩn, và không chỗ nào thỏa mãn cả ba. Chuyện ấy thì không ai còn sợ nữa. Mọi người lấy nghiệm bình phương tối thiểu, và để cho chắc, họ tính hai lần, mỗi trang thư một lần.

| Số cuối cùng trong thư | Tính từ hai đường | Tính từ cả ba đường |
|---|---:|---:|
| 2,001 | $(1;\ 1)$ | $(0{,}49988;\ 1{,}49987)$ |
| 2,002 | $(0;\ 2)$ | $(0{,}50012;\ 1{,}50013)$ |

Ma trận mới có số điều kiện $1{,}4$. Cánh cửa sổ kia từng dời cái bánh đi $1{,}4$ cây số, bây giờ chỉ dời được $35$ xen-ti-mét, chưa bằng bề rộng một cái hố. Với chỗ $(0{,}5;\ 1{,}5)$, con số cuối cùng trong thư đáng lẽ phải là $2{,}0015$. Đã chỉ ghi ba chữ số thập phân thì dù ở trang nào ông bạn cũng không thể viết ra số ấy.

::: {.verse}
**Người cẩn thận**

| Ông trông từ ban công,
| Ghi vào thư một hướng.
| Sang cửa bếp ngó thêm,
| Thế là chắc, ông tưởng.
|
| Năm mét có khác gì,
| Vẫn một đường như cũ.
| Hai lần nói một điều,
| Nghe hai lần chưa đủ.
|
| Bà cối xay phơi chăn,
| Từ bên hông nhìn lại.
| Một đường cắt ngang qua,
| Bánh nằm ngay giữa bãi.
:::

Thuyền trưởng định vị con tàu cũng làm như thế: ông ngắm hai ngọn hải đăng ở hai hướng khác hẳn nhau, chứ không ngắm hai ngọn đứng sát cạnh nhau. Còn một bác sĩ hầu như lần nào cũng cho uống hai thứ thuốc cùng lúc thì có trong tay hai cột gần như song song. Bác sĩ nói được là người bệnh đã đỡ, nhưng khó mà nói được đỡ nhờ thứ thuốc nào.

## Con đường đã đi

![Hình 6. Phải làm gì khi các đường gần như song song.](figs/06-vi.svg)

::: {.verse}
**Sợi mì và số điều kiện**

| Hai tia ngắm sát một phương,
| Sai trong gang tấc, lạc đường thật xa.
| Lấy dài chia ngắn, xem qua,
| Mới hay sai số hóa ra nhường nào.
| Chớ đem chuyển vị nhân vào,
| Sai bình phương lại, vọt cao tận trời.
| Tính hoài cũng thế mà thôi,
| Đi vòng sang phía khác rồi ngắm thêm.
:::

Họ đào ở chính giữa hai cái hố, và lưỡi xẻng chạm vào thiếc. Cái bánh ba mươi tuổi cứng chẳng kém gì cái hộp. Ở mặt trong nắp hộp, ông bạn cẩn thận đã sơn vị trí chính xác của chỗ chôn, đủ sáu chữ số, để sau này không ai phải mất công đi tìm.

Alice giữ lại một mẩu bột. Phương bị cây cán kéo dài nhất và phương bị ép nhiều nhất vuông góc với nhau. Trước khi cán đã vậy, cán xong vẫn vậy, dù $A$ đã làm xoay, làm lệch gần hết mọi thứ khác. Có ai dặn trước điều ấy đâu. Phải chăng trong ma trận nào cũng giấu một góc vuông như thế?

## Bí mật toán học

> **Số điều kiện.** Cho ma trận $A$ cỡ $m\times n$ có các cột độc lập tuyến tính. Gọi $\sigma_{\max}$ và $\sigma_{\min}$ là giá trị lớn nhất và nhỏ nhất của $\lVert A\mathbf x\rVert/\lVert\mathbf x\rVert$ khi $\mathbf x$ chạy qua mọi vector khác $\mathbf 0$. Khi đó $\sigma_{\min}>0$ và
> $$\kappa(A)=\frac{\sigma_{\max}}{\sigma_{\min}}\ge1.$$
>
> **Sai số trong số liệu.** Gọi $\hat{\mathbf x}$ là nghiệm bình phương tối thiểu ứng với $\mathbf b$, và giả sử giá trị khớp $\mathbf p=A\hat{\mathbf x}$ khác $\mathbf 0$. Nếu $\mathbf b$ thay đổi một lượng $\Delta\mathbf b$ còn $A$ giữ nguyên thì
> $$\frac{\lVert\Delta\hat{\mathbf x}\rVert}{\lVert\hat{\mathbf x}\rVert}\le\kappa(A)\,\frac{\lVert\Delta\mathbf b\rVert}{\lVert\mathbf p\rVert}.$$
> Nếu $A$ vuông thì $\mathbf p=\mathbf b$.
>
> **Bình phương.** $\kappa(A^{\mathsf T}A)=\kappa(A)^2$.

Phân số $\lVert A\mathbf x\rVert/\lVert\mathbf x\rVert$ cho biết $\mathbf x$ dài ra gấp mấy lần. Mệnh đề thứ hai chính là đường về từ sợi mì, viết trong hai dòng. Giá trị khớp của $\Delta\mathbf b$ là cái bóng của $\Delta\mathbf b$ nên không dài hơn $\Delta\mathbf b$, vì thế $\sigma_{\min}\lVert\Delta\hat{\mathbf x}\rVert\le\lVert\Delta\mathbf b\rVert$. Lại có $\lVert\mathbf p\rVert\le\sigma_{\max}\lVert\hat{\mathbf x}\rVert$. Chia bất đẳng thức đầu cho $\sigma_{\min}$, bất đẳng thức sau cho $\sigma_{\max}$, rồi ghép lại. Làm sao tìm được hai độ giãn của một ma trận cho trước là chuyện của chương 13, chứng minh công thức bình phương cũng vậy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Điều kiện xấu | Hai lần ngắm từ một ngôi nhà | Biết khi nào một sai số nhỏ là nguy hiểm |
| Phần dư nhỏ | Năm chỗ trải dài sáu cây số, chỗ nào cũng khớp | Đừng coi khớp là đúng |
| $\sigma_{\max}$ và $\sigma_{\min}$ | Bề dài và bề rộng của sợi mì | Thấy ma trận làm gì với từng phương |
| $\kappa(A)$ | Độ giãn lớn nhất chia cho độ giãn nhỏ nhất | Biết có thể mất bao nhiêu chữ số |
| $\kappa(A^{\mathsf T}A)=\kappa(A)^2$ | Miếng bột bị cán hai lượt | Chọn $QR$ thay cho $A^{\mathsf T}A$ |
| Điều kiện và tính ổn định | Lá thư, và chiếc máy thè lưỡi | Biết nên đo lại hay nên tính cách khác |
| Cách chữa | Dây phơi bên cối xay | Ngắm từ một phía khác |

## Thử nghĩ xem

1. Giả sử người bạn ở gần hơn một trăm lần, và đường thứ hai là $x+1{,}1y=2{,}1$. Đổi cánh cửa sổ thì số cuối thành $2{,}101$. Giao điểm lúc trước ở đâu, bây giờ ở đâu, và đã dời đi bao xa?
2. $A$ có các cột $(2;0;0)$ và $(0;0{,}01;0)$. Hãy tìm $\kappa(A)$. Phải làm gì với ẩn thứ hai để số điều kiện thành $1$?
3. Một chương trình báo $\kappa(A)=1\,000\,000$, còn số liệu chỉ có bốn chữ số đáng tin. Phần dư rất nhỏ. Bạn sẽ nói gì với người chủ của số liệu?

::: {.answers}
**Lời giải.** 1. Lúc đầu $0{,}1y=0{,}1$ nên giao điểm là $(1;1)$. Sau đó $0{,}1y=0{,}101$ nên $y=1{,}01$ và $x=0{,}99$. Giao điểm dời $14$ mét, bằng một phần trăm khoảng cách trong truyện, vì góc giữa hai đường lớn hơn khoảng một trăm lần. 2. $\lVert A\mathbf x\rVert^2=4x_1^2+0{,}0001x_2^2$. Vậy $\sigma_{\max}=2$, $\sigma_{\min}=0{,}01$ và $\kappa(A)=200$. Hãy đo ẩn thứ hai bằng một đơn vị lớn gấp $200$ lần. Số đo của ẩn nhỏ đi $200$ lần, còn cột thì dài ra $200$ lần, thành $(0;2;0)$. 3. Trong trường hợp xấu nhất mất sáu chữ số, mà số liệu chỉ có bốn. Đáp số có thể ở rất xa sự thật, và phần dư nhỏ không cãi lại được điều đó. Chương trình tốt hơn cũng không cứu được. Cần đo thêm từ phía khác, hoặc bớt ẩn đi.
:::

## Ghi chú lịch sử

**Một lời mắng.** Từ "ill-conditioned", tức "điều kiện xấu", đã quen thuộc từ trước khi Alan Turing tìm cách đo xem nó nghĩa là gì. Năm 1948 ông đăng một bài báo về sai số làm tròn khi tính toán với ma trận, nhan đề "Rounding-off Errors in Matrix Processes". Ông nhận xét rằng đôi khi người ta dùng từ ấy "merely as a term of abuse applicable to matrices or equations", nghĩa là chỉ để mắng một ma trận hay một phương trình. Nhưng phần nhiều từ ấy có nghĩa gần với điều ông sắp định nghĩa, và những số đo ông đưa ra được ông gọi là "condition number", số điều kiện. Cũng năm ấy ông rời Phòng thí nghiệm Vật lý Quốc gia Anh để đến Manchester, nơi người ta đang chế tạo một chiếc máy tính.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)", MacTutor. MacTutor History of Mathematics, "Alan Mathison Turing".*
