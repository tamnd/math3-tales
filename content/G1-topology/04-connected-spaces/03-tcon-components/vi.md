---
title: Nhà vua cắt băng khánh thành
form: 2
quote: "Có bao nhiêu đảo tôi thuộc hết. Trong đầu thì không, trong bụng thì có."
by: "Con hải âu đã ăn bản danh sách"
---

Một con hải âu đã ăn mất bản danh sách các hòn đảo. Con chim đậu trên lan can thuyền của nhà vua, vẻ mặt no nê đến mức ai cũng tin là danh sách không thiếu đảo nào. Ở vùng biển này, thứ gì nhô lên khỏi mặt nước đều là của nhà vua, thế mà bây giờ ngài chẳng biết mình có bao nhiêu. Cậu bé Oliver được cử trèo lên cột buồm để đếm. Cậu gọi xuống rằng có bảy. Cô bé Alice thì chèo xuồng đi một vòng, đếm được năm, và cả năm cô đều đã đặt tay vào.

Oliver đếm các đỉnh đồi. Có hai hòn đảo mà mỗi đảo có hai quả đồi, ở giữa là bãi cỏ thấp mà đứng trên cột buồm, qua màn sương, thì không nhìn ra. Nhà vua muốn biết ai đúng, còn con hải âu chẳng giúp được gì. Khi nào thì hai quả đồi ở trên cùng một đảo?

## Bắt đầu từ đâu cũng được

Ở đây chỉ tính đất liền. Không gian của ta là tất cả chỗ đất khô gộp lại, còn nước thì không thuộc không gian ấy. Trong phòng bản đồ, ta gọi một tập là **liên thông** nếu không cắt được tập ấy thành hai phần đều mở. Một tập là mở nếu quanh mỗi cư dân của tập có một vùng nhỏ vẫn thuộc tập ấy.

Oliver nhìn từ trên cao, muốn thấy ngay tất cả các đảo. Alice thì bắt đầu từ một chỗ. Lấy một chỗ $x$ bất kỳ trên cạn, rồi xét mọi tập liên thông chứa $x$: vết chân bạn đang đứng, bãi cỏ, bãi cỏ cùng quả đồi, cả con đường ven biển. Gộp tất cả lại. Các tập ấy có chung chỗ $x$, mà trong phòng bản đồ ta đã biết những tập liên thông có một chỗ chung thì gộp lại vẫn liên thông. Vậy tập gộp được cũng liên thông, và không có tập liên thông nào chứa $x$ mà lớn hơn được nữa. Tập này gọi là **thành phần liên thông** của $x$. Nói cho chính xác thì "hòn đảo" chính là cái ấy.

![Hình 1. Bảy đỉnh đồi và năm hòn đảo. Từ cột buồm không nhìn thấy bãi cỏ thấp trên đảo A và đảo D.](figs/01-vi.svg)

Nếu Alice bắt đầu từ chỗ khác thì sao? Giả sử thành phần của $x$ và thành phần của $y$ có chung một chỗ, dù chỉ một chỗ thôi. Khi ấy gộp hai thành phần lại vẫn được một tập liên thông. Nhưng cả hai đều đã lớn hết mức, không lớn thêm được nữa. Vậy chúng là một. Hai thành phần thì hoặc trùng nhau, hoặc không có chỗ chung nào, và chỗ nào cũng thuộc một thành phần. Đất đai tự chia thành các thành phần, chẳng ai cần đến bản danh sách.

![Hình 2. Bên trái, các tập liên thông quanh x lớn dần thành thành phần của x. Bên phải là hai tập liên thông có một chỗ chung: gộp lại vẫn liên thông, nên không thể là hai thành phần.](figs/02-vi.svg)

::: {.verse}
**Cách đếm đảo**

| Chọn ngay một chỗ mà đi,
| Chỗ nào liền được tức thì gộp vào.
| Qua đồi, qua bến, qua rào,
| Gộp cho kỳ hết chỗ nào thì thôi.
| Ấy là một đảo xong rồi,
| Tìm đồi còn sót, tới nơi lại làm.
:::

## Những cây cầu

Nhà vua cho bắc cầu. Mỗi cây cầu là một dải liên thông, và điều quan trọng là hai đầu cầu cũng thuộc cầu và nằm trên đất. Khi ấy đảo thứ nhất và cây cầu có một chỗ chung, cây cầu và đảo thứ hai cũng vậy. Cả ba thành một thành phần. Cây cầu nào thiếu tấm ván cuối, không chạm tới bờ, thì tự mình là một thành phần, và chỉ tổ vướng chân.

| Cầu | Nối | Số thành phần sau đó |
|---|---|---|
| chưa có | | $5$ |
| 1 | $A$ và $B$ | $4$ |
| 2 | $B$ và $C$ | $3$ |
| 3 | $A$ và $C$ | $3$ |
| 4 | $D$ và $E$ | $2$ |
| 5 | $C$ và $D$ | $1$ |

![Hình 3. Năm hòn đảo và năm cây cầu, đánh số theo thứ tự xây. Cầu 3 vẽ màu xám vì chỉ nối những chỗ đã nối với nhau từ trước.](figs/03-vi.svg)

Cầu 3 tốn kém chẳng thua gì các cầu kia mà con số vẫn như cũ, vì $A$ và $C$ vốn đã cùng một thành phần. Cầu ấy cho ta một lối đi vòng mới, đi dạo thì tốt. Mỗi cây cầu làm số thành phần giảm đi một hoặc để nguyên. Muốn biết thế nào thì hỏi xem hai đầu cầu có ở cùng một thành phần không.

## Dải ruy băng

Lễ khánh thành cầu thứ năm, người ta đưa nhà vua cái kéo. Ngài lấy hơi quá tay. Ngài cắt hẳn một phần ba ở chính giữa dải ruy băng để làm kỷ niệm, còn hai sợi chỉ ở mép vết cắt thì ở lại với hai phần kia. Bây giờ có hai dải ruy băng, mà dải nào cũng có khúc giữa. Ngài không sao dừng tay được.

Trong túi Oliver có cái thước mang từ nhà đi, và ta lấy chiều dài cả dải ruy băng làm $1$. Mỗi lượt, dải nào cũng bị cắt mất một phần ba ở giữa, còn hai đầu mút thì luôn được giữ lại.

| Lượt | Số dải | Mỗi dải dài | Tổng cộng dài |
|---|---|---|---|
| $0$ | $1$ | $1$ | $1$ |
| $1$ | $2$ | $\frac13$ | $0{,}667$ |
| $2$ | $4$ | $\frac19$ | $0{,}444$ |
| $3$ | $8$ | $\frac1{27}$ | $0{,}296$ |
| $5$ | $32$ | $\frac1{243}$ | $0{,}132$ |
| $10$ | $1024$ | $\frac1{59\,049}$ | $0{,}017$ |

![Hình 4. Năm lượt đầu. Mỗi lượt, dải nào cũng mất một phần ba ở giữa, còn hai đầu mút ở lại.](figs/04-vi.svg)

Mỗi lượt còn lại hai phần ba chiều dài, nên sau $n$ lượt còn $\left(\frac23\right)^n$, và số này gần $0$ bao nhiêu cũng được. Hãy tưởng tượng nhà vua đã cắt đủ mọi lượt, mỗi số $1,2,3,\dots$ một lượt. Phần còn lại có chiều dài bằng $0$. Oliver đoán là chẳng còn gì, hoặc cùng lắm còn mấy sợi chỉ ở mép các vết cắt.

Các đầu mút thì còn thật. Nhưng hãy xét chỗ $\frac14$. Chỗ ấy nằm ở một phần ba bên trái. Phóng to phần này lên ba lần cho dài bằng $1$ thì chỗ ấy đứng ở $\frac34$, thuộc một phần ba bên phải. Lại phóng to phần bên phải lên ba lần thì chỗ ấy đứng ở $3\cdot\frac34-2=\frac14$, y như ban đầu. Cứ thế trái, phải, trái, phải mãi. Chỗ $\frac14$ không bao giờ rơi vào khúc giữa. Chỗ ấy cũng không phải là đầu mút của vết cắt nào. Cứ phóng to như thế thì sau vài lượt, một đầu mút sẽ đứng ở $0$ hoặc ở $1$, rồi từ đó không nhúc nhích nữa.

![Hình 5. Đường đi của chỗ 1/4 qua các lượt: trái, phải, trái, phải.](figs/05-vi.svg)

Mỗi chỗ còn lại đều có một địa chỉ như thế, là một từ dài vô tận viết bằng hai chữ cái $T$ (trái) và $P$ (phải). Ngược lại, mỗi từ như vậy dẫn đến một chỗ. Các chữ cái của từ chỉ ra những dải nằm lồng trong nhau, càng ngày càng ngắn, ngắn bao nhiêu cũng được. Những dải ấy khép dần vào đúng một chỗ, và chỗ ấy nằm trong tất cả các dải. Có tất cả bao nhiêu từ? Giả sử có người ghi được hết vào một danh sách đánh số. Ta viết một từ mới: chữ cái đầu khác với chữ cái đầu của từ số $1$, chữ cái thứ hai khác với chữ cái thứ hai của từ số $2$, cứ thế mà viết. Từ mới này khác mỗi từ trong danh sách ở ít nhất một chữ cái, vậy không có trong danh sách. Thế là không danh sách đánh số nào ghi được hết. Đám bụi trên vạt áo nhà vua không có chiều dài, mà lại nhiều đến mức không đếm được.

Các thành phần của đám bụi là gì? Hai hạt có địa chỉ khác nhau thì đến một lượt nào đó sẽ đi về hai phía. Lúc ấy giữa hai hạt có một khúc đã bị cắt bỏ. Bụi ở bên trái chỗ trống ấy là một phần, bụi ở bên phải là phần kia. Cả hai phần đều mở, vì nhờ chỗ trống mà mỗi hạt có được một vùng riêng. Tập liên thông thì không thể có hạt ở cả hai bên. Vậy không tập liên thông nào chứa hai hạt, và mỗi thành phần chỉ là một hạt. Không gian như thế gọi là **hoàn toàn không liên thông**.

## Bụi không cô đơn

Đến đây ta dễ nghĩ tới những hòn đá kê chân giữa nước, hòn nào đứng riêng hòn ấy. Nhưng thử tìm một hạt bụi đứng một mình xem! Lấy một hạt và một vùng bất kỳ quanh hạt ấy. Cắt đủ nhiều lượt thì dải chứa hạt ấy ngắn đến mức nằm gọn trong vùng, mà trong dải ít nhất hai đầu mút vẫn còn. Vậy trong vùng luôn có thêm hạt khác. Không có hạt nào mà chỉ một mình đã là tập mở.

| Không gian | Thành phần của một chỗ | Thành phần có mở không? |
|---|---|---|
| năm hòn đảo | cả hòn đảo | có |
| các hòn đá kê chân, mỗi hòn một điểm | một điểm | có |
| đám bụi của nhà vua | một điểm | không |
| mọi phân số trên đường thẳng | một điểm | không |

Hàng cuối nói rằng các phân số cũng là bụi, vì giữa hai phân số $a<b$ bao giờ cũng cắt được ở số $a+\frac{b-a}{\sqrt2}$. Số này nằm giữa hai số kia và không phải phân số, vì $\sqrt2$ không phải phân số. Không gian mà mỗi điểm đứng riêng đã là tập mở gọi là không gian rời rạc. Những hòn đá thì rời rạc, còn bụi và các phân số thì không.

Thành phần thì bao giờ cũng đóng. Thật vậy, nếu trong mọi vùng quanh chỗ $p$ đều có người của thành phần thì thêm $p$ vào vẫn được một tập liên thông. Ta đã thấy điều này trong phòng bản đồ. Nhưng thành phần vốn đã lớn hết mức, nên $p$ đã ở trong đó từ trước. Nếu chỉ có hữu hạn thành phần thì các thành phần còn mở nữa. Lấy một chỗ trong một thành phần. Với mỗi thành phần khác, quanh chỗ ấy có một vùng mà thành phần kia không lấn vào. Trong hữu hạn vùng thì có vùng nhỏ nhất, và vùng ấy tránh được tất cả. Khi có vô số thành phần thì chưa chắc có vùng nhỏ nhất, và đám bụi cho thấy điều ấy có thể sai.

## Hai cái đinh và thanh rào bị mất

Dọc bến cảng có một hàng rào, và hàng rào này còn dành cho ta một bất ngờ nữa. Các thanh rào dựng đứng, cao bằng nhau, cách chỗ $0$ lần lượt là $1,\frac12,\frac13,\frac14$ và cứ thế. Ngay ở chỗ $0$ thì thanh rào đã mất, chỉ còn hai cái đinh, đinh dưới là $p$ và đinh trên là $q$. Không gian của ta gồm tất cả các thanh rào và hai cái đinh.

Ta chơi trò cắm cờ: đỏ hoặc xanh, quanh mỗi cư dân có một vùng chỉ một màu. Mỗi thanh rào liên thông nên chỉ có một màu. Vùng nhỏ quanh $p$ chứa chân của mọi thanh rào đủ gần, nên từ một thanh nào đó trở đi, thanh nào cũng cùng màu với $p$. Vùng nhỏ quanh $q$ chứa đầu trên của các thanh ấy, nên từ một thanh nào đó trở đi, thanh nào cũng cùng màu với $q$. Vậy $p$ và $q$ cùng một màu cờ. Chia không gian này kiểu gì cũng không tách được hai cái đinh.

![Hình 6. Hàng rào mất một thanh. Chân của những thanh ở gần nằm trong vùng quanh p, đầu trên của chúng nằm trong vùng quanh q.](figs/06-vi.svg)

Thế thì $p$ và $q$ có cùng một thành phần không? Không. Lấy một thanh rào bất kỳ. Hai bên thanh ấy đều trống, nên riêng thanh ấy là một phần mở của không gian, còn tất cả những gì còn lại là phần mở kia. Tập liên thông thì không thể nằm vắt qua cả hai phần. Vậy tập liên thông đã chứa $p$ thì không dính mẩu nào của thanh ấy, và với mọi thanh khác cũng thế. Chỉ còn lại $p$ và $q$, mà hai cái đinh thì là hai mảnh. Thành phần của $p$ chỉ có $p$. Tất cả những chỗ mà không cách chia cả không gian nào tách khỏi $p$ được thì hợp thành **tựa thành phần liên thông** của $p$, gọi tắt là tựa thành phần, ở đây là $\{p,q\}$. Thành phần liên thông luôn nằm trong tựa thành phần, nhưng có thể nhỏ hơn. Đây là lời nhắc cho ai chơi trò cắm cờ. Nếu hai chỗ có thể mang hai màu cờ khác nhau thì chúng thuộc hai thành phần khác nhau. Nếu không bao giờ khác màu được, chúng vẫn có thể thuộc hai thành phần khác nhau.

Những điều này dùng để làm gì? Máy tính đếm tế bào trong một tấm ảnh cũng làm như Alice: bắt đầu từ một chấm tối, thêm vào mọi chấm tối chạm vào đấy, khi không thêm được nữa thì xong tế bào số một. Sau cơn bão, kỹ sư điện lực đếm các thành phần của lưới điện. Và ai muốn tìm hiểu một không gian lớn thì có thể xét riêng từng thành phần, vì một tập liên thông không bao giờ nằm vắt qua hai thành phần.

## Con đường đã đi

![Hình 7. Từ chuyện đếm đảo đến thanh rào bị mất.](figs/07-vi.svg)

::: {.verse}
**Dải ruy băng**

| Vua đem khúc giữa cắt phăng,
| Hai đầu còn lại, lại hăng cắt liền.
| Cắt hai, cắt bốn, triền miên,
| Kéo cùn, vải vụn rơi bên mạn tàu.
| Bây giờ dài ngắn còn đâu,
| Mà sao hạt bụi trước sau vẫn đầy.
:::

Trên đường về, thuyền ra khỏi vùng biển ấy và ghé vào một hòn đảo trông như lưỡi liềm. Ở bưu điện giữa đảo có hai chồng thư. Một ông cụ sống ở mũi bên này của lưỡi liềm, một bà cụ sống ở mũi bên kia. Hai người viết thư cho nhau đã bốn mươi năm mà chưa hề gặp mặt. Cả đảo là một thành phần, Alice đã kiểm tra rồi. Nhưng như thế đã chắc là có đường đi từ cửa nhà này sang cửa nhà kia chưa?

## Bí mật toán học

> **Thành phần liên thông.** Thành phần $C(x)$ của điểm $x\in X$ là hợp của mọi tập con liên thông của $X$ chứa $x$. Tập này liên thông, đóng, và là tập liên thông lớn nhất chứa $x$. Các thành phần lập thành một phân hoạch của $X$. Nếu chỉ có hữu hạn thành phần thì chúng đều mở.
>
> **Hoàn toàn không liên thông** nghĩa là $C(x)=\{x\}$ với mọi $x$. Ví dụ: các không gian rời rạc, tập các số hữu tỉ $\mathbb Q$ và tập Cantor. Hai không gian sau không rời rạc.
>
> **Tựa thành phần.** $Q(x)$ là giao của mọi tập vừa mở vừa đóng chứa $x$. Luôn có $C(x)\subseteq Q(x)$. Trong không gian compact Hausdorff thì hai tập này bằng nhau, nhưng không phải không gian nào cũng vậy. (Hausdorff nghĩa là hai điểm bất kỳ có hai lân cận không chạm nhau.)

Tập Cantor là đám bụi của dải ruy băng. Phân hoạch là cách chia thành những tập không có điểm chung và không bỏ sót gì. Chữ "compact" sẽ được kể ở chương sau. Hàng rào kia không compact, vì thanh rào bị mất vẫn chưa tìm thấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thành phần liên thông | Bắt đầu từ một chỗ, chỗ nào liền thì gộp vào | Nói cho chính xác thế nào là một hòn đảo |
| Số thành phần | Mỗi cây cầu bớt đi một hoặc để nguyên | Biết một mạng lưới gắn với nhau ra sao |
| Hoàn toàn không liên thông | Đám bụi trên vạt áo nhà vua | Biết có không gian mà không hai điểm nào liền nhau |
| Rời rạc | Những hòn đá kê chân | Khỏi nhầm với đám bụi |
| Địa chỉ | Trái, phải, trái, phải | Gọi tên từng hạt, và thấy không danh sách nào ghi hết |
| Tựa thành phần | Hai cái đinh của thanh rào bị mất | Phân biệt "không tách được" với "liền một mảnh" |

## Thử nghĩ xem

1. Một xứ gồm các số từ $0$ đến $1$ kể cả hai đầu, các số ở giữa $2$ và $3$ không kể hai đầu, và số $4$. Xứ ấy có những thành phần nào, thành phần nào mở?
2. Sau bốn lượt cắt thì có bao nhiêu dải, tổng cộng dài bao nhiêu? Sau tất cả các lượt, chỗ $\frac13$ có còn không?
3. Một không gian gồm $0$ và các số $1,\frac12,\frac13,\frac14,\dots$ Thành phần của $0$ là gì? Thành phần ấy có mở không?

::: {.answers}
**Lời giải.** 1. Là ba phần vừa kể. Trong xứ này cả ba đều mở, kể cả phần thứ nhất và điểm $4$ đứng một mình, vì mỗi phần có chỗ trống ngăn với các phần khác, và chỉ có hữu hạn phần. 2. Có $2^4=16$ dải, mỗi dải dài $\frac1{81}$, tổng cộng $\frac{16}{81}$, khoảng $0{,}198$. Chỗ $\frac13$ là đầu mút sau lượt thứ nhất, mà đầu mút thì không bao giờ bị cắt. Địa chỉ của chỗ ấy là $T$ rồi sau đó toàn $P$. 3. Chỉ là $\{0\}$, vì ngay bên dưới số $\frac1n$ nào cũng có chỗ trống để cắt, nên không số $\frac1n$ nào ở chung một mảnh với $0$. Thành phần này không mở: trong mọi vùng quanh $0$ đều có một số $\frac1n$. Còn mỗi điểm $\frac1n$ đứng riêng thì là tập mở.
:::

## Ghi chú lịch sử

**Đám bụi có trước Cantor.** Tập còn lại của dải ruy băng mang tên Georg Cantor, người đã mô tả tập ấy năm 1883. Nhưng Henry Smith, sinh năm 1826 ở Dublin và sống ở Oxford, đã mô tả một tập như thế trước đó tám năm, trong một bài báo năm 1875 đăng ở kỷ yếu của Hội Toán học London. Chuyện này có vẻ ít người biết hơn những công trình khác của ông, chẳng hạn dạng chuẩn của ma trận mang tên Smith. Mỗi dải bị cắt bỏ một phần, cắt nữa, cắt mãi, và còn lại một tập không có lấy một đoạn ruy băng nào, cũng không có hạt nào đứng một mình.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Henry John Stephen Smith", MacTutor History of Mathematics Archive.*
