---
title: Sáu họa sĩ, một bức tường
form: 2
quote: "Vẽ khéo thì bắt đầu từ số 0 và dừng cũng ở số 0. Chỉ khổ khúc giữa, vì ở đó có đồng nghiệp."
by: "Họa sĩ 3, trên cái thang buộc vào cột 5"
---

Trưa thứ Bảy, trong phòng khiêu vũ của khách sạn có sáu họa sĩ và sáu cái thang có bánh xe. Bác Victor phải đi mượn năm người. Bức tường dài ba mươi sáu mét, có mười ba cột phẳng đánh số từ $0$ đến $12$, và một dòng sông phải chảy suốt từ đầu này sang đầu kia. Họa sĩ 1, 2, 3 vẽ từ đầu bên trái, họa sĩ 4, 5, 6 vẽ từ đầu bên phải. Bốn giờ chiều, hai nửa gặp nhau ở cột $6$. Nửa sông bên trái xanh lam. Nửa sông bên phải xanh lục. Chẳng ai làm sai cả, vì trong đơn đặt hàng chỉ ghi "nước".

Thế là cãi nhau. Màu của ai đè lên màu của ai, và đè tới đâu?

Sáu người cùng vẽ một bức tường thì làm sao để không ai nhìn ra chỗ người này dừng và người kia bắt đầu?

## Ai với tới đâu

Việc đầu tiên giáo sư Abel muốn biết là ai làm được ở chỗ nào. Mỗi cái thang được buộc dây vào chân một cột, để không ai đẩy thang đi lạc với màu của mình: họa sĩ 1 ở cột $1$, họa sĩ 2 ở cột $3$, cứ thế đến họa sĩ 6 ở cột $11$. Sợi dây cho mỗi người làm việc sang hai bên được gần $2{,}8$, tính bằng khoảng cách giữa hai cột cạnh nhau. Chẳng hạn họa sĩ 3 ở cột $5$ với tới mọi chỗ từ $2{,}2$ đến $7{,}8$, không kể hai đầu mút. Đó là **vùng** của ông. Vì thiếu hai đầu mút nên vùng ấy là tập **mở**: quanh chỗ nào của tập cũng có một mẩu tường nhỏ nằm trọn trong tập. (Vùng của họa sĩ 1 và của họa sĩ 6 kết thúc cùng với bức tường. Sau đó không còn tường nữa, nên ở đấy chẳng thiếu gì.) Ta gọi các vùng là $U_1,U_2,\dots,U_6$. Gộp lại, chúng phủ kín bức tường.

![Hình 1. Bức tường với các cột, sáu vùng, và chỗ giáp của dòng sông ở cột 6. Chỗ có vòng tròn rỗng không thuộc về vùng.](figs/01-vi.svg)

Các vùng chồng lên nhau. Chỗ nào trên tường cũng có một, hai hoặc ba họa sĩ với tới được, và vì thế họ mới cãi nhau. Ai cũng muốn kẻ một đường trên tường, mình ở một bên. Nhưng kẻ đường ấy ở đâu thì ở đấy xanh lam lại đụng xanh lục.

Oliver muốn cho công bằng. Ở mỗi chỗ, tất cả những người với tới được hãy trộn màu theo phần bằng nhau. Hai người thì mỗi người một nửa, ba người thì mỗi người một phần ba. Alice ghi lại xem ở mỗi chỗ màu lục chiếm bao nhiêu.

| Chỗ | 4,1 | 4,3 | 5,7 | 5,9 | 6,1 | 6,3 | 7,7 | 7,9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Họa sĩ | 2, 3 | 2, 3, 4 | 2, 3, 4 | 3, 4 | 3, 4 | 3, 4, 5 | 3, 4, 5 | 4, 5 |
| Phần màu lục | 0 | 1/3 | 1/3 | 1/2 | 1/2 | 2/3 | 2/3 | 1 |

Tới chỗ $4{,}2$ thì họa sĩ 4 vào cuộc, và vừa vào đã chiếm ngay một phần ba. Thế là dòng sông nhảy từ không có chút lục nào lên một phần ba, rồi còn nhảy nữa ở $5{,}8$, ở $6{,}2$ và ở $7{,}8$. Trước có một chỗ gợn, giờ có bốn. Công bằng với họa sĩ, nhưng nước thì không chảy như thế.

![Hình 2. Phần màu lục khi chia đều. Cứ có một họa sĩ vào hay ra là nhảy một bậc.](figs/02-vi.svg)

## Bước vào với hai bàn tay không

Người gỡ rối lại là ông chơi dương cầm, dù chính ông không hay. Ông đang tập cho buổi tối, để một bài nhỏ dần đi trong lúc bài sau lớn dần lên. Alice lắng nghe. Cô không nói được bài mới bắt đầu từ lúc nào. Hẳn là từ im lặng.

Vậy mỗi họa sĩ $i$ nhận một **phần góp** $\varphi_i(x)$ ở mỗi chỗ $x$, gọi tắt là phần, là một số từ $0$ đến $1$ cho biết bao nhiêu sơn ở đó là của người ấy. Đi dọc tường, phần của mỗi người có thể lớn lên hay nhỏ đi, miễn là không có chỗ gợn, và phải theo hai luật. Ở mỗi chỗ, sáu phần cộng lại bằng $1$:

$$\varphi_1(x)+\varphi_2(x)+\varphi_3(x)+\varphi_4(x)+\varphi_5(x)+\varphi_6(x)=1.$$

Và phần của mỗi họa sĩ phải về $0$ từ trước khi hết vùng của mình. Một họ các phần góp như thế gọi là một **phân hoạch đơn vị**. Đơn vị ở đây là số $1$, và ở mỗi chỗ, số $1$ ấy được chia cho các họa sĩ.

Nhưng tìm đâu ra sáu hàm số mà chỗ nào cộng lại cũng đúng bằng $1$? Thoạt đầu thì không tìm. Cứ lấy sáu hàm chưa khớp đã, rồi sửa sau.

Hãy đưa cho mỗi họa sĩ một cây cọ có độ mạnh $\psi_i(x)$. Gần cột của mình, trong khoảng cách $1$, độ mạnh là $1$. Sau đó cọ yếu đi đều đều, và từ khoảng cách $2{,}5$ trở ra thì bằng $0$, tức là trước chỗ hết vùng ở $2{,}8$. Tất nhiên các độ mạnh này cộng lại không ra $1$. Ở cột $3$, họa sĩ 2 có $1$, họa sĩ 1 và họa sĩ 3 mỗi người $\frac13$, tổng là $\frac53$. Vậy ta chia từng độ mạnh cho tổng:

$$\varphi_i(x)=\frac{\psi_i(x)}{\psi_1(x)+\dots+\psi_6(x)}.$$

Ở cột $3$ ta được $\frac15$, $\frac35$ và $\frac15$, cộng lại vừa đúng $1$. Không thể khác được, vì một tổng đem chia cho chính tổng ấy thì bằng $1$. Các phần cũng không có chỗ gợn. Các cây cọ không gợn, nên tổng của chúng cũng không gợn. Nơi nào tổng khác $0$, độ mạnh và tổng đổi một chút thì thương cũng chỉ đổi một chút.

| Chỗ | Cọ 1, 2, 3 | Tổng | Phần 1 | Phần 2 | Phần 3 |
|---:|---|---:|---:|---:|---:|
| 1 | 1; 1/3; 0 | 4/3 | 3/4 | 1/4 | 0 |
| 2 | 1; 1; 0 | 2 | 1/2 | 1/2 | 0 |
| 2,5 | 2/3; 1; 0 | 5/3 | 2/5 | 3/5 | 0 |
| 3 | 1/3; 1; 1/3 | 5/3 | 1/5 | 3/5 | 1/5 |
| 3,5 | 0; 1; 2/3 | 5/3 | 0 | 3/5 | 2/5 |

![Hình 3. Ở trên là sáu cây cọ. Ở dưới là sáu phần xếp chồng lên nhau. Chỗ nào chúng cũng lấp đầy chiều cao 1.](figs/03-vi.svg)

Vậy tổng không được bằng $0$ ở chỗ nào cả. Ở mỗi chỗ phải có ít nhất một cây cọ đang làm việc.

::: {.verse}
**Bài sau nối bài trước**

| Sáu người, sáu chiếc thang con,
| Cãi nhau ai mất, ai còn bao nhiêu.
| Tiếng đàn đang dạo buổi chiều,
| Bài kia nhỏ xuống, dắt dìu bài sau.
| Bài sau có vội gì đâu,
| Khởi từ yên lặng, hồi lâu mới đầy.
:::

Giờ thì đến dòng sông. Họa sĩ 1, 2, 3 pha màu lam, họa sĩ 4, 5, 6 pha màu lục, và mỗi người chỉ quét đúng phần của mình. Vậy phần màu lục là $\varphi_4+\varphi_5+\varphi_6$.

| Chỗ | 4,5 | 5 | 5,5 | 6 | 6,5 | 7 | 7,5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Phần màu lục | 0 | 1/5 | 2/5 | 1/2 | 3/5 | 4/5 | 1 |

![Hình 4. Dòng sông khi chia phần. Nước đổi từ lam sang lục trên quãng dài bằng ba khoảng cột, và không có chỗ gợn nào.](figs/04-vi.svg)

Các họa sĩ thôi cãi nhau. Ai cũng được dùng sơn của mình, trong vùng của mình, khỏi phải nghĩ tới người khác. Nói chung, họa sĩ $i$ có thể có hẳn một bức tranh riêng $f_i$, chỉ vẽ trên vùng của mình. Bức tranh trên tường khi ấy là

$$g(x)=\varphi_1(x)f_1(x)+\dots+\varphi_6(x)f_6(x),$$

trong đó họa sĩ nào không với tới $x$ thì tính là $0$. Ở mỗi chỗ, $g(x)$ là màu trộn của những bức tranh có mặt ở đó. Nếu hai bức vốn đã giống nhau, chẳng hạn cùng là $0{,}7$, thì trộn xong vẫn thế: $\frac25\cdot0{,}7+\frac35\cdot0{,}7=0{,}7$.

## Dừng lại trước mép

"Thế nếu phần của tôi về $0$ vừa đúng lúc hết vùng thì sao?" họa sĩ 5 hỏi. Ông này không thích bỏ phí tường. Sao cứ phải về $0$ sớm hơn một quãng?

Vì họa sĩ chỉ biết bức tranh của mình ở trong vùng, còn sát mép thì chuyện gì cũng có thể xảy ra. Giả sử họa sĩ 5 đang ở cách mép vùng một quãng nhỏ $t$. Phần của ông ở đó là $t$, về $0$ rất êm. Nhưng càng gần mép ông càng tô đậm, với độ đậm $\frac1t$. Khi $t=\frac1{10}$, ông góp vào bức tranh $\frac1{10}\cdot10=1$. Khi $t=\frac1{100}$ thì $\frac1{100}\cdot100=1$, và cứ thế cho đến tận mép. Qua khỏi mép là $0$. Thế là nhảy từ $1$ xuống $0$, dù riêng phần của ông không có chỗ gợn nào.

![Hình 5. Bên trái, phần chỉ về 0 ở đúng mép, và phần nhân với tranh bị nhảy. Bên phải, phần dừng sớm hơn, và không còn chỗ nhảy.](figs/05-vi.svg)

Vì thế ta xét những chỗ mà phần khác $0$, cùng với mọi chỗ mà chúng đến gần bao nhiêu cũng được. Tập đóng ấy gọi là **giá** của phần. Giá phải nằm trong vùng, kể cả mép của giá. Với họa sĩ 3, giá đi từ $2{,}5$ đến $7{,}5$, tính cả hai đầu mút, còn vùng đi từ $2{,}2$ đến $7{,}8$. Giữa hai thứ có một quãng ông không làm gì, và ở quãng ấy chẳng thể xảy ra chuyện gì.

## Vẫn việc ấy, nhưng không có thước

Trên tường, ta có được các cây cọ nhờ khoảng cách tới cột. Ở một thế giới không ai đo được gì thì phải làm cách khác, và bác Victor nhận ra trước cả giáo sư. Cách ấy là chồng phim trong của bác.

Thế giới ấy phải **chuẩn tắc**: mỗi điểm riêng lẻ là một tập đóng, và hai tập đóng không có điểm chung luôn nằm trong hai tập mở không có điểm chung. Khi đó, giữa một tập đóng và một tập mở bao quanh lúc nào cũng còn chỗ cho một đường viền nữa, và bổ đề Urysohn cho ta một hàm bằng $1$ trên tập đóng, bằng $0$ ở ngoài tập mở. Đó chính là một cây cọ. Muốn có cọ thì trong mỗi vùng phải có sẵn một mảnh đóng, mà các mảnh ấy gộp lại vẫn phải phủ kín tường.

Không thể để tất cả cùng lùi một lúc, mỗi người lùi về những chỗ chỉ mình với tới. Họa sĩ 1 sẽ chỉ giữ đoạn tường từ $0$ đến $0{,}2$, và ngay sau đó là một lỗ hổng. Phải lùi lần lượt. Họa sĩ 1 xem những chỗ nào không thuộc vùng của ai khác. Đó là đoạn từ $0$ đến $0{,}2$, một tập đóng nằm trong $U_1$. Giữa tập ấy và $U_1$ còn chỗ cho một đường viền, và ông vẽ đường ấy, chẳng hạn ở $2$. Đó là vùng nhỏ của ông, và tường vẫn được phủ kín. Đến lượt họa sĩ 2 làm y như vậy, nhưng bây giờ họa sĩ 1 chỉ còn vùng nhỏ. Đoạn từ $2$ đến $2{,}2$ chỉ còn họa sĩ 2 với tới, nên ông phải giữ, còn những chỗ khác thì tùy ông. Sau sáu lượt, ai cũng có một vùng nhỏ hơn, mép của vùng mới nằm trong vùng cũ, và không lúc nào hở ra một lỗ.

![Hình 6. Lùi lần lượt. Màu cam là chỗ chỉ một họa sĩ với tới khi đến lượt mình. Chỗ đó phải giữ. Dưới cùng là họa sĩ 2 sau cả hai lần thu, với ba vùng và cây cọ của ông.](figs/06-vi.svg)

Họ thu vùng hai lần như thế, nên mỗi người có ba vùng lồng nhau: vùng lớn lúc đầu, vùng vừa và vùng nhỏ. Trong vùng nhỏ, kể cả mép, cọ có độ mạnh $1$. Ra khỏi vùng vừa, cọ tắt hẳn, độ mạnh là $0$. Các vùng nhỏ phủ kín tường, nên ở mỗi chỗ có ít nhất một cây cọ đang làm việc, và phép chia cho ta các phần.

Nếu chỉ có hai họa sĩ thì ta gặp lại người quen. Họa sĩ 1 với tới mọi chỗ trừ hòn đảo đen $A$, họa sĩ 2 với tới mọi chỗ trừ hòn đảo trắng $B$. Trên $A$, phần của họa sĩ 1 là $0$. Trên $B$ họa sĩ 2 không với tới, chỉ có một mình họa sĩ 1, nên phần của ông là $1$. Vậy phần của ông là một bức tranh đi từ đen đến trắng, không có chỗ gợn. Các phần góp cho ta lại đúng bổ đề Urysohn.

## Quả địa cầu từ hai tấm bản đồ

Giáo sư Abel có mang theo một quả địa cầu. Ông bảo, không tấm bản đồ phẳng nào vẽ được cả quả cầu mà không phải xé, nhưng hai tấm thì được: một tấm cho mọi chỗ trừ cực Nam, một tấm cho mọi chỗ trừ cực Bắc. Vùng của mỗi tấm là một tập mở, và hai vùng phủ kín quả cầu. Bây giờ có người muốn một quy tắc cho biết mỗi bước nhỏ trên quả cầu dài bao nhiêu. Tấm nào cũng có sẵn một quy tắc như vậy, cứ đếm trên giấy kẻ ô dùng để vẽ bản đồ. Nhưng bản đồ phẳng thế nào cũng sai độ dài ở đâu đó, nên ở chỗ hai tấm chồng lên nhau, hai quy tắc không khớp. Đem trộn theo hai phần thì được một quy tắc cho cả quả cầu, không có chỗ giáp. Các nhà hình học dùng phân hoạch đơn vị vào những việc như thế.

![Hình 7. Hai tấm bản đồ, hai phần. Chỗ nào tô càng đậm thì phần của tấm bản đồ ấy càng lớn. Chỗ nào trên quả cầu hai phần cũng cộng lại bằng 1.](figs/07-vi.svg)

Nhiều chương trình ghép ảnh chụp thành một tấm ảnh rộng cũng làm như vậy. Ở chỗ hai ảnh chồng nhau, chúng cho ảnh này mờ dần trong lúc ảnh kia rõ dần, với hai trọng số cộng lại bằng $1$.

Còn nếu một bức tường cần đến vô hạn họa sĩ thì sao? Khi ấy tổng của vô hạn phần phải có nghĩa, nên người ta đòi thêm một điều: quanh mỗi chỗ phải có một vùng nhỏ mà trong đó chỉ có hữu hạn họa sĩ làm việc. Một bức tường dài vô tận, cứ cách một cột lại có một họa sĩ, là như vậy, vì không chỗ nào có quá ba người. Còn những thế giới nào khác cho phép điều ấy thì để hôm khác hãy hỏi.

## Con đường đã đi

![Hình 8. Con đường từ một chỗ giáp đến những phần cộng lại bằng một.](figs/08-vi.svg)

::: {.verse}
**Phần của mỗi người**

| Phần tôi, phần bạn, phần ai,
| Cộng đâu cũng một, chẳng hai bao giờ.
| Sơn tôi nhạt tới chỗ mờ,
| Sơn người bên cạnh đã chờ hiện lên.
| Mỗi người một khúc nối liền,
| Dòng sông một dải trôi yên trên tường.
:::

Tối Chủ nhật, cả khách sạn khiêu vũ bên ba mươi sáu mét nước. Chỉ một vị khách không nhảy. Ông Edmund, trưởng bưu cục Topolia, đứng trước dòng sông với một lá thư trong tay, hết nhìn thư lại nhìn tường. Phong bì không ghi tên phố, cũng không ghi số nhà. Ở chỗ đáng lẽ là địa chỉ, ai đó đã tô ba ô vuông nhỏ, một ô đen, một ô xám vừa, một ô trắng. Một bức tranh có nói được ngôi nhà nằm ở đâu không?

## Bí mật toán học

> **Phân hoạch đơn vị.** Cho $X$ là một không gian chuẩn tắc, và $U_1,\dots,U_n$ là các tập mở phủ $X$. Khi đó có các hàm liên tục $\varphi_1,\dots,\varphi_n:X\to[0,1]$ sao cho
>
> $$\operatorname{supp}\varphi_i\subseteq U_i\qquad\text{và}\qquad\varphi_1(x)+\dots+\varphi_n(x)=1\ \text{ với mọi }x\in X.$$
>
> Nếu với mỗi $i$, hàm $f_i:U_i\to\mathbb R$ liên tục, thì $g=\varphi_1f_1+\dots+\varphi_nf_n$ liên tục trên $X$, trong đó $\varphi_if_i$ được tính là $0$ ở ngoài $U_i$.

Cách đọc các ký hiệu. $\varphi$ là chữ Hy Lạp phi, còn $\psi$ trong truyện là chữ psi. Số nhỏ ở dưới cho biết đang nói tới họa sĩ nào, và $n$ là số họa sĩ. $\varphi_i:X\to[0,1]$ nghĩa là hàm số cho mỗi điểm của $X$ một số từ $0$ đến $1$. $\operatorname{supp}\varphi_i$ là giá, tức bao đóng của tập mọi $x$ có $\varphi_i(x)\ne0$. Dấu $\subseteq$ đọc là "nằm trong", và $x\in X$ nghĩa là $x$ là một điểm của $X$. $\mathbb R$ là đường thẳng gồm tất cả các số. Vì sao $g$ liên tục? Gần một điểm của $U_i$, tích $\varphi_if_i$ được làm từ hai hàm liên tục. Một điểm ở ngoài $U_i$ thì không thuộc giá, mà giá là tập đóng, nên quanh điểm ấy có một vùng nhỏ mà trong đó tích bằng $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Các phần cộng lại bằng $1$ | Sáu họa sĩ, một dòng sông | Nhiều bức tranh ở từng vùng thành một bức |
| Làm cọ trước, rồi chia cho tổng | $1$, $\frac13$, $\frac13$ thành $\frac35$, $\frac15$, $\frac15$ | Dễ có được tổng đúng bằng $1$ |
| Giá nằm trong vùng | Họa sĩ 5 dừng trước mép | Ở mép không bị nhảy |
| Thu nhỏ các vùng lần lượt | Chỗ chỉ một họa sĩ với tới | Không hở lỗ nào |
| Hai họa sĩ | Đảo đen và đảo trắng | Gặp lại bổ đề Urysohn |

## Thử nghĩ xem

1. Một bức tường đi từ $0$ đến $3$. Họa sĩ 1 với tới mọi chỗ nhỏ hơn $2$, họa sĩ 2 với tới mọi chỗ lớn hơn $1$. Phần của họa sĩ 1 là $1$ cho đến $\frac54$, rồi là $\frac72-2x$ cho đến $\frac74$, sau đó là $0$. Ở chỗ $\frac32$ hai phần bằng bao nhiêu? Hai giá có nằm trong hai vùng không?
2. Ở một chỗ nọ, ba cây cọ có độ mạnh $0{,}8$; $0{,}4$ và $0{,}4$. Ba phần là bao nhiêu? Cũng ở chỗ ấy, ba họa sĩ có các sắc độ $0{,}1$; $0{,}5$ và $0{,}9$. Tường sẽ có sắc độ nào?
3. Trên bức tường này, ở chỗ $0$, vì sao không ai nhận được phần đúng bằng $\frac12$?

::: {.answers}
**Lời giải.**

1. Ở $\frac32$, phần của họa sĩ 1 là $\frac72-3=\frac12$, nên họa sĩ 2 cũng có $\frac12$. Giá thứ nhất đi từ $0$ đến $\frac74$, nằm dưới $2$. Giá thứ hai đi từ $\frac54$ đến $3$, nằm trên $1$. Vậy cả hai đều ổn.
2. Tổng là $1{,}6$, nên ba phần là $\frac12$, $\frac14$ và $\frac14$. Tường có sắc độ $\frac12\cdot0{,}1+\frac14\cdot0{,}5+\frac14\cdot0{,}9=0{,}4$.
3. Chỉ họa sĩ 1 với tới chỗ $0$. Ở đó mọi phần khác bằng $0$, mà tổng phải là $1$, nên họa sĩ 1 có phần $1$.
:::

## Ghi chú lịch sử

**Mười lăm năm một mình.** Isaac Schoenberg sinh ở Romania và trở thành nhà toán học ở Mỹ. Trong Thế chiến thứ hai, từ năm 1943 đến năm 1945, ông làm cho Phòng thí nghiệm nghiên cứu đạn đạo của quân đội Mỹ, và ở đó ông bắt đầu nghiên cứu hàm spline. Đó là những đường cong trơn ghép từ những mẩu đơn giản. Hai bài báo nền tảng của ông ra năm 1946, và suốt khoảng mười lăm năm, đề tài này gần như của riêng ông. Rồi máy tính xuất hiện, spline được dùng khắp nơi để vẽ đường cong và để khớp đường cong với số liệu. Những mẩu đơn giản nhất làm nên spline là một hàng cọ, giống cọ của sáu họa sĩ: cây nào cũng mạnh dần rồi yếu dần, và ở chỗ nào chúng cũng cộng lại bằng $1$.

*Nguồn: J J O'Connor và E F Robertson, Isaac Jacob Schoenberg, MacTutor History of Mathematics Archive, Đại học St Andrews, mathshistory.st-andrews.ac.uk.*
