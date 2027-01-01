---
title: Cái hộp dưới nước
form: 2
quote: "Tớ được cộng ba, cậu ấy được trừ ba, mà cả hai đều đo đúng một bức vách."
by: "Alice, trong vụ cái hộp"
---

"Ai mở hộp," tờ hướng dẫn viết, "người ấy mất quyền bảo hành."

Cái hộp có tên là Mạch Nước Nhân Tạo, do hãng Edmund & Sons gửi tới. Từ tây sang đông nó dài một mét, từ nam lên bắc hai mét, cao ba mét, sáu mặt đều bằng lưới thép mau. Người coi suối đã thả nó xuống bể nhà mình. Ở đâu đó bên trong, nước sinh ra, rồi chảy qua lưới ra ngoài. Nhìn vào thì chỉ thấy một đám bọt mờ xám. Người coi suối muốn biết cái hộp cho bao nhiêu nước, vì bà phải trả tiền theo lượng nước ấy. Nhưng bà cũng muốn giữ quyền bảo hành.

Thế là ba người chỉ còn cách làm việc ở các mặt hộp. Họ áp một cái đồng hồ đo vào lưới. Đồng hồ cho biết nước chảy thẳng ra nhanh đến đâu. Nước chỉ trượt dọc theo mặt hộp thì không tính. Trên mỗi mặt, chỗ nào đồng hồ cũng chỉ một tốc độ như nhau.

| Mặt hộp | Tốc độ thẳng ra, mét trong một lượt đồng hồ cát | Diện tích, mét vuông | Chảy ra qua mặt này |
|---|---:|---:|---:|
| đông | $1$ | $6$ | $6$ |
| tây | $0$ | $6$ | $0$ |
| bắc | $8$ | $3$ | $24$ |
| nam | $0$ | $3$ | $0$ |
| nắp | $9$ | $2$ | $18$ |
| đáy | $0$ | $2$ | $0$ |
| cả sáu mặt | | | $48$ |

![Hình 1. Cái hộp và sáu mặt của nó. Mũi tên chỉ phần nước chảy thẳng ra. Qua ba mặt còn lại không có gì chảy ra.](figs/01-vi.svg)

Vậy là $48$ mét khối trong mỗi lượt đồng hồ cát. Lượng chảy ra qua một lớp vỏ như thế gọi là **thông lượng**, ta đã gặp nó ở cái lồng nhỏ. Ở đây cái lồng to bằng cả tủ quần áo. Lượng nước trong hộp không đổi, nên bao nhiêu nước chảy ra thì bên trong phải sinh ra bấy nhiêu. Nhưng sinh ra ở đâu?

## Cộng ba và trừ ba

Để tiện chuyên chở, cái hộp tháo được thành nửa nam và nửa bắc, mỗi nửa dài một mét. Alice nhận nửa nam, Oliver nhận nửa bắc. Mỗi người đo đủ sáu mặt của nửa hộp, kể cả mặt mà hai nửa từng áp vào nhau, rồi ghi lại một con số. Cả hai đều cho rằng mình làm rất tốt, cho tới lúc đem ra so.

| | Nửa nam, Alice | Nửa bắc, Oliver |
|---|---:|---:|
| đông và tây | $3$ | $3$ |
| nắp và đáy | $9$ | $9$ |
| mặt ngoài, phía nam hoặc phía bắc | $0$ | $24$ |
| vách ngăn giữa hai nửa | $+3$ | $-3$ |
| cộng lại | $15$ | $33$ |

Về bức vách ngăn thì hai người không chịu nhau. Alice lấy chiều ra làm cộng, Oliver cũng vậy. Cô khăng khăng là ba chảy ra, cậu khăng khăng là ba chảy vào. Người này đòi người kia sửa lỗi, lúc đầu còn lịch sự, sau thì dùng đến cái đồng hồ đo, cho tới khi cả hai ướt hết tay áo. Bấy giờ người coi suối đặt hai tờ giấy cạnh nhau và cộng. $15$ với $33$ là $48$.

![Hình 2. Hai nửa hộp, vẽ tách ra. Nước nào rời nửa nam qua vách ngăn thì vào nửa bắc qua chính vách ấy.](figs/02-vi.svg)

Không ai làm sai cả. Nước ra khỏi phòng này qua một bức vách thì vào phòng bên cạnh. Bức vách được tính hai lần với dấu ngược nhau, nên triệt tiêu. Còn lại chỉ có lớp vỏ của cả cái hộp. Ta đã thấy chuyện này với những sợi chỉ trong tấm lưới, còn ở đây nó xảy ra với những bức vách.

Oliver liền muốn có thêm vách. Trong đầu, ta cắt được cái hộp thành sáu hình lập phương cạnh $1$, và với mỗi hình lại cộng sáu mặt của nó.

| Hình lập phương ở độ cao | Phía nam | Phía bắc |
|---|---:|---:|
| từ $2$ tới $3$ | $7$ | $13$ |
| từ $1$ tới $2$ | $5$ | $11$ |
| từ $0$ tới $1$ | $3$ | $9$ |
| cộng lại | $15$ | $33$ |

![Hình 3. Sáu hình lập phương, nhìn từ phía đông. Con số trong mỗi hình là lượng nước chảy ra qua sáu mặt của riêng nó. Đường màu cam là vách ngăn giữa hai nửa.](figs/03-vi.svg)

Muốn làm vậy, ta phải biết cả tốc độ ở bên trong, và tờ hướng dẫn có ghi. Từ góc thấp nhất ở phía tây nam, ta tính $x$ mét về phía đông, $y$ mét về phía bắc và $z$ mét lên cao. Khi đó vận tốc của nước là $(x^3;y^3;z^2)$. Ở mặt đông thì $x=1$ và $x^3=1$, đúng như đồng hồ đã chỉ.

Cứ cắt tiếp mãi thì còn lại gì? Với một hình lập phương rất nhỏ ở một chỗ, truyện đầu của chương này đã có câu trả lời: thông lượng đi ra xấp xỉ bằng độ phân kỳ ở đó nhân với thể tích. Ở đây độ phân kỳ là $3x^2+3y^2+2z$. Lấy giá trị của nó ở chính giữa mỗi hình nhỏ, nhân với thể tích rồi cộng lại, ta được:

| Cạnh của hình nhỏ | Số hình | Tổng của độ phân kỳ nhân thể tích |
|---:|---:|---:|
| $1$ | $6$ | $45$ |
| $\frac12$ | $48$ | $47{,}25$ |
| $\frac1{10}$ | $6000$ | $47{,}97$ |

Các con số tiến tới $48$, còn bản thân các tổng thì tiến tới tích phân của độ phân kỳ trên cả cái hộp. Cái gì chảy ra qua lớp vỏ thì chính là cái đã sinh ra bên trong.

## Một chiếc que từ nam lên bắc

Có đúng chính xác là $48$ không, và với trường nào cũng thế chứ? Để trả lời, ta có một cách thứ hai, không cần tới hình lập phương nhỏ nào.

Lấy một chiếc que thẳng và mảnh xuyên qua hộp, từ mặt nam tới mặt bắc. Chỗ nào nó cũng dày như nhau, chẳng hạn $0{,}01$ mét vuông, và ta chỉ nhìn phần nước chảy về phía bắc. Ở đầu nam, nước vào que với tốc độ $0$, ở đầu bắc nước ra với tốc độ $8$. Vậy riêng chiếc que này cho $8\cdot0{,}01=0{,}08$. Sao cuối que lại nhiều hơn? Vì tốc độ $y^3$ đã tăng dọc đường. Phần tăng cả thảy là tổng của mọi phần tăng nhỏ dọc theo que, tức là tích phân của $3y^2$ từ $0$ tới $2$, bằng $8$. Đó là định lý cơ bản trong quyển giải tích thứ nhất: cộng tốc độ tăng suốt dọc đường thì được cuối trừ đầu.

![Hình 4. Một chiếc que xuyên qua hộp. Chiều cao các cột là tốc độ về phía bắc. Ở cuối que là tổng của mọi phần tăng dọc đường.](figs/04-vi.svg)

Giờ ta xếp các que sát nhau cho đầy hộp. Các đầu que cho thông lượng qua mặt bắc và mặt nam. Phần bên trong các que cho tích phân của $\partial Q/\partial y$ trên cả cái hộp, vì trong không gian ta được phép cộng theo từng que một, như ở Chương 10. Ta làm y như vậy với $P$ bằng các que từ tây sang đông, và với $R$ bằng các que từ dưới lên trên. Ba phần ấy là $24$, $6$ và $18$. Với mọi trường khác có các đạo hàm riêng liên tục và với mọi cái hộp khác, cách làm vẫn thế.

::: {.verse}
**Bức vách ở giữa**

| Nàng rằng nước chảy ra ba,
| Chàng rằng ba ấy chảy qua phía này.
| Đo đi đo lại ướt tay,
| Một dòng nước ấy, một ngày cãi nhau.
| Cộng hai tờ giấy bạc màu,
| Ba đi, ba đến, trước sau vẹn tròn.
:::

## Khi lớp vỏ nằm nghiêng

Trong suối không phải cái gì cũng hình hộp. Nếu que đi ra qua một lớp vỏ nghiêng thì sao? Nó cắt ở lớp vỏ một miếng lớn hơn so với ở mặt thẳng. Bù lại, nước chảy xiên qua miếng ấy, và chỉ tính phần tốc độ dọc theo mũi tên $\mathbf n$, mũi tên dài $1$ chỉ thẳng ra ngoài.

| Góc giữa que và $\mathbf n$ | Diện tích vỏ cho $1$ xăng-ti-mét vuông que | Phần tốc độ theo $\mathbf n$ | Tích |
|---:|---:|---:|---:|
| $0^\circ$ | $1$ | $1$ | $1$ |
| $60^\circ$ | $2$ | $0{,}5$ | $1$ |
| $75^\circ$ | $3{,}86$ | $0{,}26$ | $1$ |

![Hình 5. Cùng một chiếc que kết thúc ở ba lớp vỏ. Vỏ càng dốc thì vết cắt càng lớn, còn phần dọc theo mũi tên càng nhỏ.](figs/05-vi.svg)

Tích luôn bằng $1$, nếu bỏ qua sai số làm tròn. Vậy que nào thì cũng đưa qua mọi lớp vỏ một lượng như nhau. Lý lẽ với những chiếc que do đó đúng cho mọi khối mà mỗi que, theo cả ba hướng, vào một lần và ra một lần. Quả cầu là một khối như thế, quả trứng, cái lều, hay một cái ống tròn có nắp và đáy cũng vậy.

Cái ống là món người coi suối mua tiếp theo: bán kính $2$, cao $3$, dựng đứng, cũng trường $(x^3;y^3;z^2)$ tính từ tâm của đáy. Qua nắp có $9$ nhân với diện tích $4\pi$, tức là $36\pi$, qua đáy không có gì. Với mặt tròn xung quanh thì phải cộng $x^4+y^4$ chia cho $2$, suốt một vòng. Oliver bắt đầu từ đó, rồi bỏ đi xem cá.

Alice chọn phần bên trong. Ở cách trục một khoảng $r$, độ phân kỳ là $3r^2+2z$. Trong tọa độ trụ của Chương 11, vòng tròn cách trục một khoảng $r$ dài $2\pi r$, nên ta được

$$\int_0^3\!\!\int_0^2(3r^2+2z)\,2\pi r\,dr\,dz=72\pi+36\pi=108\pi.$$

Vậy mặt tròn xung quanh phải cho $108\pi-36\pi=72\pi$. Khi Oliver quay lại và cộng cho xong, cậu cũng ra đúng số ấy.

![Hình 6. Cái ống với lớp vỏ được trải rời ra. Mặt tròn xung quanh trải phẳng thì dài $4\pi$ và cao $3$. Ba phần cộng lại bằng đúng con số mà phần bên trong cho trong một dòng.](figs/06-vi.svg)

## Chỉ thấy lớp vỏ thì vật to bao nhiêu?

Quy luật còn dùng được theo chiều ngược lại. Trường $(x;y;z)$ có độ phân kỳ bằng $3$ ở mọi nơi. Vậy thông lượng của nó qua một lớp vỏ bằng ba lần thể tích bên trong. Với quả cầu bán kính $a$ có tâm ở $0$, nước của trường này chảy thẳng góc qua vỏ với tốc độ $a$. Vỏ có diện tích $4\pi a^2$, nên thể tích là

$$\frac13\cdot a\cdot4\pi a^2=\frac43\pi a^3.$$

Có một điều không được quên. Chiếc que cần một tốc độ thay đổi liền mạch dọc đường. Giả sử nước trong hộp đứng yên ở dưới độ cao $1$, còn phía trên độ cao ấy thì chảy lên với tốc độ $5$. Khi đó có $5\cdot2=10$ chảy ra ở nắp, và không có gì chảy vào ở đáy. Thế nhưng độ phân kỳ bằng $0$ ở phía dưới độ cao $1$, và cũng bằng $0$ ở phía trên. Toàn bộ nước sinh ra trong lớp mỏng ở giữa, nơi tốc độ nhảy vọt và không có đạo hàm. Ai chỉ cộng độ phân kỳ thì bỏ sót nó.

## Con đường đã đi

![Hình 7. Từ sáu mặt hộp tới toàn bộ bên trong.](figs/07-vi.svg)

Người coi suối trả tiền cho bốn mươi tám. Khi hết hạn bảo hành, họ mở hộp ra. Bên trong có một miếng bọt biển màu xám và một tờ hướng dẫn thứ hai, cảm ơn khách hàng đã không mở hộp. Mạch nước đã hoạt động ra sao, tờ này cũng không nói. Ngay chiều hôm ấy Euclid dọn vào ở trong hộp. Thế là giữa hộp có một vật mà nước không đi qua, và chiếc que từ nam lên bắc phải ra khỏi nước, vượt qua con mèo, rồi lại vào nước. Quy luật nói gì về một khối có lỗ ở bên trong?

## Bí mật toán học

> Cho $E$ là một khối sao cho mỗi đường thẳng song song với một trong ba trục, nếu có đi qua phần trong, thì vào một lần và ra một lần. Cho lớp vỏ $\partial E$ gồm hữu hạn mảnh trơn, và $\mathbf n$ là vector đơn vị chỉ ra ngoài. Cho $\mathbf F$ có các đạo hàm riêng cấp một liên tục trên một miền mở chứa $E$.
>
> **Định lý Gauss:** $$\iint_{\partial E}\mathbf F\cdot\mathbf n\,dS=\iiint_E\operatorname{div}\mathbf F\,dV.$$
>
> **Thể tích tính qua lớp vỏ:** $$\operatorname{vol}(E)=\frac13\iint_{\partial E}(x;y;z)\cdot\mathbf n\,dS.$$

Ở vế trái, $dS$ là một diện tích nhỏ trên vỏ, ở vế phải, $dV$ là một thể tích nhỏ. Nói bằng lời: thông lượng đi ra qua lớp vỏ bằng tích phân bội ba của độ phân kỳ trên phần bên trong. Định lý này còn gọi là định lý phân kỳ. Nếu lớp vỏ dựng đứng ở chỗ rìa, như quả cầu ở xích đạo, thì trước hết ta lấy một bó que nhỏ hơn một chút rồi cho nó lớn dần. Ở đây ta không làm chi tiết bước này.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Vách bên trong triệt tiêu | Cộng ba và trừ ba | Hiểu vì sao chỉ còn lớp vỏ ngoài |
| Những chiếc que | Từ mặt nam tới mặt bắc | Có quy luật chính xác, nhờ định lý cơ bản của giải tích |
| Lớp vỏ nghiêng | Nhiều vỏ hơn, ít phần dọc mũi tên hơn | Đưa quy luật từ cái hộp sang quả cầu và cái ống |
| Chọn vế ngắn hơn | Oliver bỏ đi xem cá | Cân nhắc giữa vỏ và bên trong trước khi tính |
| Thể tích qua lớp vỏ | Quả cầu trong trường $(x;y;z)$ | Tìm thể tích mà không cần vào trong |

## Thử nghĩ xem

1. Trường là $(xy;\ yz;\ zx)$, cái hộp là hình lập phương cạnh $1$ có một góc ở $(0;0;0)$, nằm về phía đông, phía bắc và phía trên góc ấy. Thông lượng đi ra qua lớp vỏ là bao nhiêu?
2. Một cái lều có bốn góc $(0;0;0)$, $(1;0;0)$, $(0;1;0)$ và $(0;0;1)$. Hãy dùng trường $(x;y;z)$ để tìm thể tích của nó. Vì sao ba trong bốn mặt cho $0$?
3. Một trường tốt ở mọi nơi và có độ phân kỳ bằng $0$ ở mọi nơi. Người ta treo vào đó một quả cầu, và qua nửa trên của vỏ có $7$ chảy vào. Ở nửa dưới thì sao?

::: {.answers}
**Lời giải.** 1. Độ phân kỳ là $y+z+x$. Trên hình lập phương, mỗi số trong ba số ấy có giá trị trung bình $\frac12$, và thể tích là $1$, nên thông lượng là $\frac32$. 2. Trên ba mặt ở góc, trường chạy dọc theo mặt chứ không xuyên qua. Trên mặt nghiêng, $\mathbf n=\frac1{\sqrt3}(1;1;1)$ và $x+y+z=1$, nên tốc độ thẳng ra là $\frac1{\sqrt3}$. Diện tích của mặt này là $\frac{\sqrt3}2$. Thông lượng là $\frac12$, và thể tích bằng một phần ba số ấy, tức là $\frac16$. 3. Ở đó có $7$ chảy ra. Trong quả cầu không sinh ra gì cả, nên hai nửa cộng lại phải bằng $0$.
:::

## Ghi chú lịch sử

**Lần thứ ba mới được in.** Mikhail Ostrogradski tới Paris năm 1822 để học toán. Ông bị cướp dọc đường, và về sau, khi người cha không gửi tiền nữa, ông bị đưa ra tòa vì nợ. Cauchy đã trả nợ cho ông. Ngày 13 tháng 2 năm 1826, Ostrogradski nộp cho Viện Hàn lâm một bài viết, trong đó ông phát biểu và chứng minh định lý của truyện này ở dạng tổng quát. Bài ấy nằm lại ở dạng bản thảo. Ông trình bày định lý lần nữa ở Paris vào tháng 8 năm 1827, rồi ở St. Petersburg vào tháng 11 năm 1828, và bản sau cùng này được in năm 1831. Gauss không biết bài ấy, và trong thập niên 1830 ông chứng minh những trường hợp riêng của định lý. Ngày nay định lý thường chỉ mang tên Gauss.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Mikhail Vasilevich Ostrogradski", MacTutor History of Mathematics.*
