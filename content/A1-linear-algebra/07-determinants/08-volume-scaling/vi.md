---
title: Khi cả thế giới co lại
form: 2
quote: "Cậu ấy chưa ăn sáng, thế là vặn cho thị trấn to gấp đôi. Giờ thì cả thị trấn chưa ai ăn sáng."
by: "Bác thợ bánh bằng gỗ, cạnh cái khuôn to tướng"
---

Thị trấn nằm trên một tấm ván dài bằng cái giường, còn nhà thờ thì cao bằng cái ấm trà. Giáo sư dựng thị trấn vào một mùa đông ông tìm mãi không ra cặp kính, nên phố xá hơi xiêu vẹo, còn tiệm bánh thì có đến hai cửa trước. Sau một trong hai cửa ấy là bác thợ bánh, đẽo bằng gỗ và dài bằng ngón tay. Thứ gì ở đây cũng được đo vừa khít. Quanh quảng trường quấn một dải ruy băng, mái tiệm bánh mới sơn, và trong lò có một cái khuôn đựng đúng một thìa bột.

Cái núm bên mép ván đang ở số $1$. Oliver chưa ăn sáng. Cậu nhìn chỗ bột, rồi vặn núm sang số $2$. Lập tức thị trấn dài gấp đôi, rộng gấp đôi, cao gấp đôi, và không còn nhét vừa cái tủ nữa. Chỉ có ruy băng, sơn và bột là không lớn lên, vì đó là đồ lấy từ bếp thật. Thế là phải đặt mua lại. Thị trấn gấp đôi, Oliver ghi, vậy ruy băng gấp đôi, sơn gấp đôi, bột gấp đôi. Khi cả thế giới to gấp đôi thì mỗi vật trong đó to lên bao nhiêu?

![Hình 1. Một đoạn ruy băng, một mảng mái và một ổ bánh, khi núm ở số 1 và khi núm ở số 2.](figs/01-vi.svg)

## Ruy băng, sơn và bột

Ruy băng thì đúng. Dải ruy băng chỉ có chiều dài, mà chiều dài đã tăng gấp đôi.

Sơn thì mới được nửa mái đã hết. Mái nhà có cả dài lẫn rộng. Đặt mái cũ lên mái mới, ta thấy bên cạnh còn chỗ cho một mái nữa, và phía sau còn chỗ cho hai mái nữa. Vậy cần bốn lon sơn.

Bột còn thiếu nhiều hơn. Khuôn mới chứa được tám ổ bánh cũ: bốn ổ ở lớp dưới, bốn ổ ở lớp trên.

::: {.verse}
**Oliver tính nhầm**

| Thị trấn to gấp đôi,
| Oliver cười khà:
| "Ruy băng, sơn và bột,
| Cứ gấp đôi thôi mà!"
|
| Ruy băng quấn vừa khít,
| Mái nhà sơn dở dang:
| Hai lon còn thiếu nửa,
| Bốn lon mới đàng hoàng.
|
| Hai thìa bột trong khuôn
| Nằm bẹp như lá bài.
| Phải thêm sáu thìa nữa,
| Cậu xúc đến mỏi vai.
:::

Cổng nào kéo mọi chiều theo cùng một hệ số $s$ thì có ma trận $sI$: trên đường chéo chính là $s$, các chỗ khác là $0$. Theo truyện 7.3, định thức là tích các số trên đường chéo chính, và mỗi chiều góp một thừa số $s$:

$$\det(sI_n)=s^n$$

Ở đây $I_n$ là ma trận đơn vị có $n$ hàng, mỗi chiều một hàng.

| Núm vặn | Ruy băng, $s$ | Sơn, $s^2$ | Bột, $s^3$ |
|---:|---:|---:|---:|
| 1/2 | 1/2 | 1/4 | 1/8 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 4 | 8 |
| 3 | 3 | 9 | 27 |

Cho nên nói "to gấp đôi" thì chưa nói được gì, chừng nào chưa biết ta đang đo cái gì. Cũng vì thế mà chân voi không giống chân chuột. Một con vật to gấp đôi theo mọi chiều thì nặng gấp tám, nhưng nếu cưa ngang xương chân, vết cưa chỉ rộng gấp bốn. Con vật lớn phải có chân to hơn hẳn chân chuột soi qua kính lúp.

## Chín phần mười của mọi thứ

Ai cắt đi một phần mười cái bánh thì còn lại chín phần mười. Bác đo đất cho rằng tính bánh như thế là đủ. Nhưng cái núm không cắt bánh thành miếng. Ở số $0{,}9$, cái núm làm bánh ngắn đi, hẹp đi và thấp đi, chiều nào cũng bớt một phần mười, và bánh chỉ còn $0{,}9^3=0{,}729$. Hơn một phần tư đã biến mất.

Một danh sách có một trăm con số là một mũi tên có một trăm chiều. Nếu mỗi con số được lấy bất kỳ từ $0$ đến $1$ thì tất cả các danh sách ấy lấp đầy một cái hộp, cũng như mọi cặp số lấy như vậy lấp đầy ô vuông đơn vị. Không ai nướng được cái bánh nhiều chiều đến thế, nhưng người làm việc với những danh sách dài thì ngày nào cũng gặp trên giấy. Bớt mỗi chiều của cái hộp một phần mười, ta còn lại

$$0{,}9^{100}\approx0{,}000027$$

Như vậy là chưa đến ba phần trăm nghìn. Hầu như mọi thứ trong cái hộp ấy đều nằm sát vách. Ai gọt ở mỗi phía một lớp chỉ dày bằng một phần hai mươi bề ngang thì đã vứt gần hết cả hộp.

![Hình 2. Phần còn lại khi mỗi chiều giữ chín phần mười. Đường cong xuống sát số 0.](figs/02-vi.svg)

## Cái ao không có cạnh

Bác đo đất chẳng để ý gì đến tiệm bánh. Bác đứng trước cái ao. Ao tròn vành vạnh, bán kính một gang, và theo công thức hình tròn thì diện tích là $\pi\approx3{,}14$ gang vuông. Bác muốn cho ao đi qua cánh cổng

$$A=\begin{pmatrix}2&1\\0{,}5&1{,}5\end{pmatrix},\qquad\det A=2\times1{,}5-1\times0{,}5=2{,}5$$

và ở bên kia hiện ra một cái ao hình bầu dục, tức là một hình elip. Con số $2{,}5$ vốn nói về một ô vuông biến thành hình bình hành. Một con số như thế liên quan gì đến ao?

Cô bé Alice giăng lên mặt ao một tấm lưới ô vuông nhỏ. Mỗi ô nhỏ chỉ là ô vuông đơn vị vẽ bé lại và đặt ở chỗ khác. Cổng làm với ô nào cũng như nhau: mỗi ô thành một hình bình hành nhỏ, và các hình bình hành ấy bằng nhau cả. Mỗi hình rộng gấp $2{,}5$ lần ô vuông của mình. Vì thế gộp tất cả các ô nằm trọn trong nước, ta cũng được gấp $2{,}5$ lần, và gộp tất cả các ô có chạm vào nước cũng vậy. Diện tích ao nằm giữa hai tổng ấy, trước khi qua cổng cũng thế mà sau khi qua cổng cũng thế.

![Hình 3. Tấm lưới đi qua cổng cùng với cái ao. Ô đậm nằm trọn trong nước, ô nhạt bị bờ ao cắt ngang.](figs/03-vi.svg)

| Cạnh của ô nhỏ | Ao tròn: ít nhất, nhiều nhất | Elip: ít nhất, nhiều nhất |
|---:|---:|---:|
| 1/2 | 1 đến 4 | 2,5 đến 10 |
| 1/5 | 2,40 đến 3,52 | 6,00 đến 8,80 |
| 1/10 | 2,76 đến 3,44 | 6,90 đến 8,60 |
| 1/50 | 3,06 đến 3,21 | 7,64 đến 8,02 |

Hai con số chênh nhau chỉ vì những ô bị bờ ao cắt ngang. Các ô ấy làm thành một dải chạy dọc bờ, và khi cạnh ô giảm một nửa thì dải ấy cũng chỉ còn rộng chừng một nửa. Vậy khoảng chênh nhỏ xuống bao nhiêu cũng được: ở đây là $1{,}12$, rồi $0{,}68$, và ở hàng cuối là $0{,}15$. Sau khi qua cổng, khoảng chênh nào cũng gấp $2{,}5$ lần, nhưng rồi cũng nhỏ dần về $0$. Vì thế chỉ có một số nằm giữa hai con số ấy với mọi tấm lưới. Với hình tròn, số ấy là $\pi$, còn với hình elip là $2{,}5\times\pi\approx7{,}85$.

Cách này dùng được cho mọi cái ao mà ta kẹp được bờ sát như vậy, và cho cả mảnh đất có hàng rào ngoằn ngoèo. Mảnh đất như thế không ghép từ những ô vuông nhỏ, nhưng nó bị kẹp giữa hai tổng ô vuông, và cổng nhân cả hai tổng với cùng một con số. Truyện 7.1 đã hứa điều này.

Nếu định thức âm, thị trấn hiện ra như trong gương. Khi ấy kim đồng hồ nhà thờ quay ngược, nhưng cái ao chỉ có độ lớn chứ không có dấu. Vậy ta bỏ dấu trừ đi: $\text{diện tích}(A(S))=|\det A|\times\text{diện tích}(S)$. Ở đây $S$ là một mảnh đất bất kỳ, còn $A(S)$ là cái hiện ra ở bên kia cổng. Trong không gian, thể tích cũng theo đúng công thức ấy.

## Điều mà con số chẳng nói

Trong tủ có ba cánh cổng cùng mang số $4$. Hai cổng chỉ kéo dọc theo các trục: một cổng kéo giãn cả hai cạnh gấp $2$, cổng kia kéo một cạnh gấp $4$, cạnh còn lại để nguyên. Người ta viết các ma trận ấy là $\operatorname{diag}(2,2)$ và $\operatorname{diag}(4,1)$: các số này nằm trên đường chéo chính, chỗ khác là $0$. Cổng thứ ba có hai hàng $(1,3)$ và $(0,4)$. Oliver cho cái ao tròn đi qua cả ba, và cậu chờ ba cái ao giống hệt nhau.

![Hình 4. Ba cánh cổng cùng số 4, và cái ao tròn sau khi qua từng cổng.](figs/04-vi.svg)

Cổng thứ nhất cho một hình tròn lớn hơn, cổng thứ hai cho một con mương, cổng thứ ba cho một hình elip nằm nghiêng. Cả ba có diện tích mặt nước bằng nhau. Định thức là một con số tính ra từ bốn con số, nên không thể nhớ hết cả bốn. Con số ấy cho biết ao rộng bao nhiêu, và ao có bị lật hay không. Còn ao tròn hay ao dài như con mương thì với nó cũng như nhau.

Khi bằng $0$, định thức cũng không cho biết còn lại cái gì. Giáo sư bấm nút, và cổng $\operatorname{diag}(2,3,0)$ lấy mất chiều cuối cùng của thị trấn. Nhà thờ, tiệm bánh và ổ bánh thành một tấm bản đồ phố. Định thức là $2\times3\times0=0$, và đúng là trên tờ giấy chẳng còn chút bột nào. Nhưng bản thân tờ giấy lại rộng gấp $6$ lần tấm ván lúc trước. Số $0$ chỉ nói về thể tích. Diện tích thì vẫn có thể còn.

![Hình 5. Thị trấn thành một tờ giấy. Thể tích bằng 0, nhưng tờ giấy vẫn có diện tích.](figs/05-vi.svg)

## Cánh cổng cong

Từ đầu đến giờ, qua cổng nào thì phố thẳng vẫn thẳng, và những ô bằng nhau vẫn thành những hình bằng nhau. Cánh cổng cuối cùng trong tủ thì khác. Cổng này giữ nguyên bề ngang $x$ và bình phương độ cao:

$$F(x,y)=(x,y^2)\qquad\text{với }y\ge0$$

Những con phố ở độ cao $0$, $1$, $2$ và $3$ chuyển đến độ cao $0$, $1$, $4$ và $9$. Khu nhà giữa hai phố đầu giữ nguyên diện tích, còn khu nhà giữa hai phố cuối rộng gấp $5$ lần. Không con số nào đúng cho cả thị trấn.

![Hình 6. Những khu nhà bằng nhau hiện ra to nhỏ khác nhau.](figs/06-vi.svg)

Nhưng ta thử nhìn một ô vuông thật nhỏ ở độ cao $y$, cạnh $h$. Bề ngang của ô vẫn là $h$. Chiều cao thành $(y+h)^2-y^2=2yh+h^2$. Vậy ô ấy rộng gấp $2y+h$ lần, và khi $h$ bé tí thì con số này gần bằng $2y$.

| Độ cao $y$ | Hệ số khi cạnh $0{,}1$ | Hệ số khi cạnh $0{,}01$ | $2y$ |
|---:|---:|---:|---:|
| 0,5 | 1,1 | 1,01 | 1 |
| 1 | 2,1 | 2,01 | 2 |
| 2 | 4,1 | 4,01 | 4 |
| 3 | 6,1 | 6,01 | 6 |

Nhìn thật gần một chỗ, cổng cong gần như một cổng có ma trận. Ta tìm hai cột của ma trận ấy bằng hai bước bé tí. Nếu ta đi sang phải một đoạn $h$ thì điểm hiện ra cũng sang phải một đoạn $h$ và không lên chút nào. Đó là $h$ lần cột $(1,0)$. Nếu ta đi lên một đoạn $h$ thì điểm hiện ra đi lên gần bằng $2yh$ và không sang phải. Đó là $h$ lần cột $(0,2y)$. Vậy ma trận là

$$\begin{pmatrix}1&0\\0&2y\end{pmatrix}$$

Mỗi số trong ma trận cho biết đoạn đường ở bên kia cổng dài gấp mấy lần bước chân của ta. Một con số như thế gọi là **hệ số góc**, hay độ dốc. Định thức của ma trận, $1\times2y-0\times0=2y$, là con số của riêng chỗ ấy. Người ta gọi đó là **định thức Jacobi**. Điều kiện $y\ge0$ là cần thiết: nếu có cả độ cao âm thì phố ở $-1$ và phố ở $1$ cùng rơi vào độ cao $1$, và thị trấn chồng lên chính mình.

Bạn đã gặp một cánh cổng như vậy trên tường lớp học. Tấm bản đồ phẳng của Trái Đất tròn không thể giữ đúng cả độ lớn lẫn hình dạng. Bản đồ đi biển thường dùng giữ hình dạng của những vùng nhỏ và để cho diện tích phình ra. Ở vĩ độ bốn mươi lăm, con số của bản đồ là $2$, còn ở vĩ độ sáu mươi là $4$. Vậy nếu hai nước rộng bằng nhau thì nước ở đó được vẽ rộng gấp bốn lần nước ở xích đạo. Biết con số của từng nơi, ta chỉ việc chia.

![Hình 7. Ba nước rộng bằng nhau, và hình của chúng trên bản đồ đi biển.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Một ý tưởng, năm bước.](figs/08-vi.svg)

Buổi tối, Oliver vặn núm về số $1$. Thị trấn lại chui vào tủ. Bột thì không co lại theo. Tám thìa bột nằm trong cái khuôn một thìa, và bác thợ bánh bằng gỗ ngập trong bột đến tận vành mũ. Mặt trong cánh cửa tủ, giáo sư đã viết sẵn:

::: {.verse}
**Viết trên cửa tủ**

| Vặn cho dài rộng gấp đôi,
| Mái đòi gấp bốn, bột đòi tám lần.
| Mỗi chiều mười giữ chín phần,
| Trăm chiều gộp lại còn gần số 0.
| Ao tròn, giăng lưới mà trông,
| Ô to gấp mấy, ao không khác gì.
| Số 0, mọi thứ phẳng lì,
| Thành tờ giấy mỏng, bột mì còn đâu.
| Cổng cong, số chẳng như nhau,
| Hỏi con số, phải thêm câu: chỗ nào?
:::

Vậy là một con số đã đủ cho khu vườn, kho thóc, tòa tháp, bãi cỏ và cái ao, và ta sẽ còn gặp lại trong nhiều chương sau. Giáo sư đi ngủ, để lại trên bàn chiếc chìa khóa của sảnh. Bên cạnh là một cỗ bài, bốn cái ống hút, một đồng xu và mấy chữ cho bọn trẻ: trước khi mở một cánh cổng, các cháu có nói trước được cổng sẽ làm gì không?

## Bí mật toán học

> **Độ co giãn thể tích.** Gọi $\mathbb R^n$ là tập hợp mọi mũi tên có $n$ con số. Cho ma trận thực $A$ cỡ $n\times n$ và tập hợp $S$ trong $\mathbb R^n$ có thể tích. Khi đó $\operatorname{vol}(A(S))=|\det A|\operatorname{vol}(S)$. Nói riêng, $\det(sI_n)=s^n$. Với $n=2$, thể tích được hiểu là diện tích.
>
> **Dấu.** Nếu $\det A>0$ thì ánh xạ giữ nguyên chiều quay. Nếu $\det A<0$ thì ánh xạ đảo chiều quay.
>
> **Ánh xạ cong.** Cho ánh xạ $F$ từ $\mathbb R^n$ vào $\mathbb R^n$ có các hệ số góc thay đổi liên tục, và gọi $J_F(\mathbf p)$ là ma trận các hệ số góc ấy tại điểm $\mathbf p$. Khi đó $|\det J_F(\mathbf p)|$ là hệ số thể tích tại $\mathbf p$.

$\operatorname{vol}$ là thể tích, còn $A(S)$ là tập hợp mọi mũi tên $A\mathbf x$ với $\mathbf x$ thuộc $S$. Cột $j$ của $J_F(\mathbf p)$ cho biết $F$ dời đi nhanh thế nào khi ta rời $\mathbf p$ mà chỉ thay đổi con số thứ $j$. Với cánh cổng trong truyện, đó là hai cột $(1,0)$ và $(0,2y)$. Tên thường gọi của $J_F(\mathbf p)$ là ma trận Jacobi, gồm các đạo hàm riêng. Muốn chứng minh trọn vẹn cho tập hợp có bờ cong, trước hết phải nói rõ thể tích là gì. Việc ấy thuộc về lý thuyết độ đo, ở một tập sau của bộ sách. Truyện này đã cho thấy ý chính, là hai tổng ô vuông nhỏ kẹp lấy cái ao. Ma trận không vuông thì không có định thức. Một ví dụ là ma trận ba hàng hai cột đặt một tờ giấy phẳng vào không gian. Các cột vẫn dựng nên một mảnh có diện tích, và Chương 11 có đồ nghề để tính.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $s^n$ | Bốn mái nhỏ trên một mái lớn, tám ổ bánh trong một khuôn | Đặt đúng lượng vật liệu cho mô hình to hơn hay nhỏ hơn |
| Nhiều chiều | Trong cái hộp một trăm chiều, gần như mọi thứ nằm sát vách | Cẩn thận với chữ "gần hết" trong những danh sách dài |
| Mọi hình | Tấm lưới ô nhỏ qua cổng cùng cái ao | Tính diện tích hình elip và những mảnh đất méo mó |
| Cùng số, khác cổng | Ba cái ao có mặt nước rộng bằng nhau | Biết định thức không nói được điều gì |
| Thể tích bằng 0 | Tấm bản đồ phố của thị trấn | Thấy rằng mất thể tích mà diện tích vẫn có thể còn |
| Định thức Jacobi | Mỗi con phố có con số riêng | Xét ánh xạ cong từng mẩu một |

## Thử nghĩ xem

1. Một chiếc xe mô hình được làm to gấp $1{,}5$ lần theo mọi chiều. Cần sơn gấp mấy lần, và kim loại gấp mấy lần nếu xe đặc ruột?
2. Cổng $\operatorname{diag}(2,3)$ biến cái ao tròn bán kính $1$ thành hình elip. Hình elip ấy có diện tích bao nhiêu? Cổng $\operatorname{diag}(-2,3)$ thì làm gì?
3. Hai cổng biến cái ao tròn thành hai cái ao có diện tích bằng nhau. Oliver kết luận rằng hai cổng là một, hay ít ra định thức của chúng bằng nhau. Cậu có đúng không?

::: {.answers}
**Lời giải.** 1. Sơn phủ một diện tích: gấp $1{,}5^2=2{,}25$ lần. Kim loại lấp đầy một thể tích: gấp $1{,}5^3=3{,}375$ lần. 2. Diện tích là $6\pi\approx18{,}85$. Cổng thứ hai có định thức $-6$. Hình elip vẫn thế, diện tích vẫn thế, nhưng mọi thứ trong đó hiện ra như trong gương. 3. Sai cả hai. Ba cánh cổng cùng số $4$ là ba cổng khác nhau. Còn định thức thì có thể trái dấu, chẳng hạn $6$ và $-6$. Chỉ có $|\det A|$ là phải bằng nhau.
:::

## Ghi chú lịch sử

**Ngôi làng trong vườn.** Ở Bourton-on-the-Water, nước Anh, năm 1936, một ông chủ quán trọ dựng mô hình cả ngôi làng trong vườn nhà mình để hút khách. Mọi chiều dài đều bằng một phần chín chiều dài thật. Thành ra mỗi bức tường ở đó chỉ có $1/81$ diện tích, và mỗi ngôi nhà chỉ có $1/729$ thể tích. Trong hai nhà thờ nhỏ có tiếng hát thánh ca. Và vì mô hình nằm trong làng, nên trong mô hình phải có một mô hình của mô hình. Và quả có thật.

*Nguồn: The Model Village, Bourton-on-the-Water, trang của ngôi làng. Hai con số 81 và 729 là chúng tôi tự tính.*

**Bữa ăn cho người khổng lồ.** Trong "Gulliver du ký" của Jonathan Swift, chàng thủy thủ Gulliver lạc đến xứ sở của những người tí hon. Các nhà toán học ở đó đo được rằng chàng cao gấp mười hai lần họ. Vì hai cơ thể đồng dạng, họ kết luận chàng cần lượng thức ăn của $1724$ người. Cách nghĩ ấy giống chuyện khuôn bánh: gấp mười hai theo mỗi chiều trong ba chiều. Chỉ có điều con số chưa đúng hẳn, vì $12^3=1728$. Thiếu mất bốn suất ăn, và cuốn sách không nói ai đã ăn.

*Nguồn: J. Swift, "Gulliver's Travels", phần I, chương 3, Project Gutenberg, eBook 829.*
