---
title: Những tấm lưới khâu liền
form: 2
quote: "Đường khâu của tớ thuộc loại nhất. Chỉ ước gì có một đường là cái cửa."
by: "Oliver, nói từ bên trong tác phẩm của mình"
---

Oliver đã tự khâu mình vào trong một cái túi, mà cậu khâu rất cẩn thận.

Trong nhà người coi suối, cậu tìm được hai tấm lưới. Một tấm phẳng, một tấm hình nửa quả cầu, cả hai đều vừa với cùng một cái vành. Cậu trải tấm phẳng ra sàn bếp, trùm nửa quả cầu lên đầu, rồi khâu hai tấm lại với nhau suốt dọc theo vành. Cậu khâu từ bên trong, vì ngồi trong thì cầm kim dễ hơn. Mũi khâu nhỏ và đều. Thắt xong nút cuối, cậu mới nhìn quanh tìm lối ra.

Trong lúc chờ người đi lấy kéo, cậu nghĩ tới các nhãn. Ở truyện trước, nhãn của mọi mắt lưới cộng lại cho thông lượng của rot qua tấm lưới. Nếu treo cái túi này xuống suối thì tổng ấy là bao nhiêu? Người coi suối đã tìm được $\pi$ cho nửa quả cầu và $\pi$ cho tấm phẳng. Vậy cậu nghĩ qua cả túi phải là $2\pi$.

![Hình 1. Oliver ngồi trong túi. Nửa quả cầu ở trên đầu, tấm lưới phẳng ở dưới chân, đường khâu chạy theo cái vành cũ.](figs/01-vi.svg)

Muốn biết sai ở đâu, ta quay lại buổi tối hôm trước.

## Một cái vành, bốn tấm lưới

Chuyện bắt đầu từ tấm lưới hình chuông ở truyện trước: cái nút tuột ra, và lưới thõng qua vành như một chiếc tất. Người coi suối bèn đem thử mọi tấm lưới mắc vừa cái vành bán kính một mét, lần nào cũng ở đúng quãng suối ấy, trong trường $\mathbf F=(z;x;y)$ có rot là $(1;1;1)$. Lần nào bà cũng chọn phía trên, tức là mũi tên $\mathbf n$ hướng lên. Như thế với mỗi tấm lưới, ta đều đi quanh vành ngược chiều kim đồng hồ khi nhìn từ trên xuống. Thông lượng của rot qua mỗi tấm thì cộng từ các nhãn, với những mắt lưới rất nhỏ.

| Lưới mắc trên vành | Diện tích, mét vuông | Chỗ thấp nhất và cao nhất | Thông lượng của rot |
|---|---:|---:|---:|
| phẳng | $3{,}14$ | $0$ và $0$ | $\pi$ |
| hình chuông, dựng đứng | $5{,}33$ | $0$ và $1$ | $\pi$ |
| hình chuông, thõng xuống như chiếc tất | $5{,}33$ | $-1$ và $0$ | $\pi$ |
| nửa quả cầu | $6{,}28$ | $0$ và $1$ | $\pi$ |

![Hình 2. Bốn tấm lưới, cắt qua giữa và nhìn từ bên cạnh. Tấm nào cũng mắc vào cùng một cái vành.](figs/02-vi.svg)

Tấm phẳng thì nhẩm được ngay. Phần của $(1;1;1)$ theo hướng $\mathbf n=(0;0;1)$ là $1$, diện tích là $\pi$. Với các tấm kia, có một lý lẽ chẳng cần đọc nhãn. Theo định lý Stokes, con số của một tấm lưới là tổng của nước dọc theo vành của nó. Vành là một, chiều đi cũng là một, nên cả bốn tấm chỉ có chung một tổng.

Điều này có ích khi tấm lưới ta đang có thì khó, mà trên cùng cái vành ấy lại có một tấm khác dễ hơn. Phía dưới cối xay, trường là $(yz;\ xz+x;\ xy)$. Rot của nó là

$$(x-x;\ y-y;\ (z+1)-z)=(0;0;1).$$

Thông lượng của rot qua nửa quả cầu là bao nhiêu? Chẳng ai phải tính toán trên mặt cầu cả. Qua tấm phẳng thì được $1$ nhân với diện tích, tức là $\pi$, vậy qua nửa quả cầu cũng là $\pi$. Nhưng trước đó phải xem trường có tốt trên cả hai tấm lưới không. Ở bể có lỗ thì không, và ở đó không được đổi lưới như thế.

## Bốn mảnh trong một phong bì

Lý do vừa rồi còn hở một chỗ. Ở truyện trước, định lý mới được nói cho một mảnh lưới trải được thành một hình chữ nhật. Còn nửa quả cầu thì hãng Edmund & Sons gửi tới bằng bưu điện, trong một phong bì, gồm bốn mảnh rời, kèm lời nhắn rằng ghép chúng lại là một thú vui. Mỗi mảnh là một phần tư, mép gồm ba sợi chỉ: một phần tư cái vành, một đường khâu đi lên tới đỉnh, và một đường khâu khác đi xuống.

Ta lấy đường khâu phía đông và đi từ vành lên đỉnh. Nó là một phần tư đường tròn. Ở góc $a$ so với mặt vành, ta đứng tại $(\cos a;0;\sin a)$ và đi theo hướng $(-\sin a;0;\cos a)$. Nước ở đó là $(z;x;y)=(\sin a;\cos a;0)$, nên phần chảy dọc lối đi là $-\sin^2a$. Từ $0$ tới góc vuông, trung bình của $\sin^2a$ là $\frac12$, còn lối đi dài $\frac\pi2$. Vậy đường khâu này cho $-\frac12\cdot\frac\pi2=-\frac\pi4$.

Các sợi khác cũng tính như thế. Ta lấy đơn vị là một phần tư của $\pi$, nên đường khâu phía đông cho $-1$. Khi đi lên, đường khâu phía bắc và phía tây đều cho $+1$, phía nam cho $-1$. Mỗi phần tư cái vành cho $+1$. Đi xuống thì mỗi đường khâu cho số đối.

| Mảnh | Vành | Đi lên | Đi xuống | Cộng lại |
|---|---:|---:|---:|---:|
| 1, từ đông tới bắc | $1$ | bắc, $+1$ | đông, $+1$ | $3$ |
| 2, từ bắc tới tây | $1$ | tây, $+1$ | bắc, $-1$ | $1$ |
| 3, từ tây tới nam | $1$ | nam, $-1$ | tây, $-1$ | $-1$ |
| 4, từ nam tới đông | $1$ | đông, $-1$ | nam, $+1$ | $1$ |
| cả bốn mảnh | $4$ | $0$ | $0$ | $4$ |

![Hình 3. Bốn mảnh nhìn từ trên xuống, vẽ tách nhau ra một chút. Đường khâu nào cũng được đi lên cho mảnh này và đi xuống cho mảnh bên cạnh.](figs/03-vi.svg)

Hãy nhìn hàng cuối. Mỗi đường khâu có mặt trong bảng hai lần với dấu ngược nhau, nên chỉ còn lại cái vành: $4$ lần một phần tư của $\pi$, tức là $\pi$.

Bảng khớp đẹp quá, Alice đâm nghi, và cô tìm cách khác để ra các số $3,1,-1,1$. Ở đây rot chỗ nào cũng là $(1;1;1)$. Vì thế chỉ cần nhìn mảnh lưới từ phía đông, từ phía bắc và từ trên xuống, rồi cộng diện tích của ba cái bóng. Bóng nào có mũi tên $\mathbf n$ hướng về phía người nhìn thì mang dấu cộng, hướng ra xa thì mang dấu trừ. Mỗi bóng là một phần tư hình tròn, diện tích $\frac\pi4$. Mũi tên của mảnh 1 hướng về phía đông, phía bắc và lên trên, nên được $1+1+1=3$. Mũi tên của mảnh 3 hướng về phía tây, phía nam và lên trên, nên được $-1-1+1=-1$. Khớp cả. Nếu rot thay đổi từ chỗ này sang chỗ khác thì không đi tắt như vậy được.

Vậy định lý đúng cho mọi tấm lưới khâu từ những mảnh như thế, miễn là trên mỗi đường khâu, hai lượt đi ngược chiều nhau. Nói cách khác, mũi tên $\mathbf n$ của hai mảnh cạnh nhau phải đứng về cùng một phía của tấm vải. Có phải tấm lưới tử tế nào cũng cắt được thành những mảnh như thế không? Với các tấm lưới trong chương này, ta nhìn thấy được chỗ cắt. Với mọi tấm khác, ở đây ta chấp nhận mà không chứng minh. Chứng minh cần tới dụng cụ của một quyển sau này, quyển G4.

## Cái vành đi đâu mất rồi?

Giờ trở lại với Oliver. Ở cái túi của cậu, vành cũng là một đường khâu. Với nửa quả cầu, $\mathbf n$ hướng lên, ta đi dọc đường này ngược chiều kim đồng hồ. Vậy với tấm phẳng ở dưới, ta phải đi thuận chiều kim đồng hồ, nếu không hai tấm chẳng khớp nhau. Theo quy tắc bàn tay phải, mũi tên của tấm phẳng khi ấy chỉ xuống dưới. So với cái túi thì cả hai mũi tên đều chỉ ra ngoài.

![Hình 4. Ở đường khâu, hai lượt đi phải ngược chiều nhau. Khi đó cả hai mũi tên đều chỉ ra ngoài túi.](figs/04-vi.svg)

Nửa quả cầu cho $\pi$, tấm phẳng cho $-\pi$. Cộng lại được $0$. Khi Oliver cộng $\pi+\pi$, cậu đã tính một tấm lưới từ bên ngoài, còn tấm kia từ bên trong.

Chuyện này không phải chỉ đúng với cái túi của cậu. Một cái túi kín thì toàn là đường khâu, dù được ghép từ những mảnh nào, và đường khâu nào cũng triệt tiêu. Vậy với mọi trường tốt, thông lượng của rot qua một túi kín bằng $0$.

::: {.verse}
**Ngồi trong mà khâu**

| Ngồi trong, kim chỉ trên tay,
| Mũi khâu đều đặn, đường may thật tài.
| Buộc xong, ngó thử ra ngoài,
| Bốn bề là lưới, gọi ai bây giờ?
| Tìm quanh mép lưới, ngẩn ngơ:
| Túi không còn mép, tổng giờ bằng không.
:::

## Đường khâu cuối cùng

Được thả ra rồi, Oliver muốn làm một thứ gì không nguy hiểm. Còn lại năm miếng lưới vuông. Cậu khâu chúng nối nhau thành một dải, định làm thắt lưng cho Euclid. Trong lúc cậu xỏ kim cho đường khâu cuối, Euclid nằm lên đầu dải lưới, lăn sang phía bên kia và kéo cả lưới lật theo. Thế là ô cuối nằm ngửa mặt sau lên, và thắt lưng bị khép lại với nửa vòng xoắn.

Alice vẽ các lối đi lên đó. Cô bắt đầu từ một ô vuông, đi ngược chiều kim đồng hồ, rồi cho mỗi ô kế tiếp một lối đi ngược chiều ở đường khâu chung. Bốn lần đầu trôi chảy. Tới đường khâu thứ năm, nơi ô cuối gặp ô đầu, hai lối đi chạy cùng một chiều.

![Hình 5. Năm ô vuông làm thành thắt lưng. Không xoắn thì cả năm đường khâu đều khớp. Xoắn nửa vòng thì đường khâu cuối bị đi hai lần theo cùng một chiều.](figs/05-vi.svg)

Sao không đổi chiều đi của ô cuối? Khi ấy đường khâu cuối khớp, nhưng đường khâu thứ tư lại không khớp. Cứ chữa một đường khâu theo cách này thì lỗi chạy sang một đường khác. Với thắt lưng không xoắn, ta chọn được mặt ngoài và mặt trong. Còn ở đây, đi một vòng là từ mặt này sang mặt kia. Cái thắt lưng này, người ta gọi là **dải Möbius**, không có hai phía. Vì vậy không ai nói được "qua nó" nghĩa là gì, và định lý không nói gì về nó.

Ra bể có lỗ thì thấy đây không chỉ là chuyện chữ nghĩa. Ở đó, tại mọi chỗ ngoài cái lỗ, rot đều bằng $0$. Ta đặt cả hai thắt lưng vòng quanh lỗ, cách lỗ một quãng. Thắt lưng không xoắn có hai mép, một mép ở xa hơn hoặc cao hơn mép kia, và khi đã chọn một phía thì hai mép được đi ngược chiều nhau. Tổng là $2\pi-2\pi=0$, đúng như phải thế. Thắt lưng xoắn nửa vòng chỉ có một mép duy nhất. Mép này đi quanh lỗ hai vòng rồi mới khép lại, và tổng dọc theo nó là $4\pi$.

| Thắt lưng quanh lỗ | Số mép | Tổng dọc theo mép | Rot ở mỗi chỗ |
|---|---|---:|---:|
| không xoắn | hai | $2\pi-2\pi=0$ | $0$ |
| xoắn nửa vòng | một, đi hai vòng | $4\pi$ | $0$ |

![Hình 6. Hai thắt lưng quanh lỗ. Chỗ nào màu xanh là ta đang nhìn thấy mặt sau. Khi xoắn nửa vòng thì chỉ có một mép, và đi hết hai vòng mới về lại chỗ xuất phát.](figs/06-vi.svg)

Ai cứ dùng định lý ở đây mà không xem có đủ hai phía không thì sẽ được $4\pi=0$.

## Con đường đã đi

![Hình 7. Từ bốn tấm lưới trên một cái vành tới chiếc thắt lưng không có phía.](figs/07-vi.svg)

Euclid không chịu đeo thắt lưng. Nhưng nó thích cái túi, nên người coi suối vá túi lại, lần này khâu từ bên ngoài. Sau đó bà treo túi xuống suối xem đường khâu có chắc không. Với rot thì khỏi đo cũng biết, vì thông lượng của nó qua túi kín bằng $0$. Nhưng chính dòng nước thì vẫn ra vào qua mọi mắt lưới. Lớp vỏ như thế nói được gì về những thứ ở bên trong?

## Bí mật toán học

> Cho $S$ là một tấm lưới ghép từ hữu hạn mảnh như ở truyện trước, với phía $\mathbf n$ khớp nhau từ mảnh này sang mảnh khác. Cho $\partial S$ là biên của nó, đi dọc theo đó với đầu ở về phía $\mathbf n$ và $S$ ở bên trái. Cho $\mathbf F$ có các đạo hàm riêng cấp một liên tục trên một miền mở chứa $S$.
>
> **Định lý Stokes:** $$\oint_{\partial S}\mathbf F\cdot d\mathbf r=\iint_S\operatorname{rot}\mathbf F\cdot\mathbf n\,dS.$$
>
> **Cùng biên, cùng một số:** nếu hai tấm lưới như thế có cùng biên, đi theo cùng một chiều, và $\mathbf F$ tốt như trên với cả hai tấm, thì thông lượng của rot qua hai tấm bằng nhau.
>
> **Không có biên thì bằng 0:** với một lưới kín, $\iint_S\operatorname{rot}\mathbf F\cdot\mathbf n\,dS=0$.
>
> **Không có hai phía** thì định lý không áp dụng được.

Biên $\partial S$ có thể gồm nhiều đường khép kín, như ở chiếc thắt lưng. Khi ấy ta cộng tổng dọc theo tất cả các đường, mỗi đường theo chiều của nó. Một mặt mà ta chọn được phía cho khớp ở mọi nơi thì gọi là mặt **định hướng được**. Điều ta đã chấp nhận mà không chứng minh là: một mặt có biên bất kỳ đều cắt được thành các mảnh như thế.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cùng vành, cùng một số | Tấm lưới phẳng và nửa quả cầu | Chọn tấm lưới nào dễ tính tổng nhất |
| Đường khâu triệt tiêu | Bốn mảnh trong một phong bì | Đưa định lý từ một mảnh sang cả tấm lưới |
| Túi kín thì cho $0$ | Oliver đi tìm cái cửa | Biết thông lượng của rot qua một vỏ kín mà không cần tính |
| Phải có hai phía | Thắt lưng của Euclid | Nhận ra lúc nào không được dùng định lý |

## Thử nghĩ xem

1. Có người bẻ cong cái vành. Bây giờ có chỗ nó cao hơn $0$, có chỗ thấp hơn, nhưng nhìn thẳng từ trên xuống thì vẫn là hình tròn bán kính $1$. Trong trường ở phía dưới cối xay, có rot là $(0;0;1)$, tổng dọc theo vành này là bao nhiêu?
2. Từ một túi kín trong một trường tốt, người ta cắt ra một cái nắp nhỏ. Thông lượng của rot qua nắp, tính theo chiều ra ngoài, là $0{,}3$. Qua phần còn lại của túi, thông lượng ấy là bao nhiêu, và với hai phần ta phải đi quanh vết cắt theo chiều nào?
3. Oliver khép một dải năm ô vuông sau khi xoay đầu dải trọn một vòng, tức là hai lần nửa vòng xoắn. Cả năm đường khâu có khớp không?

::: {.answers}
**Lời giải.** 1. Vẫn là $\pi$. Lấy một tấm lưới bất kỳ trên cái vành cong. Với rot $(0;0;1)$, ta chỉ tính cái bóng của mỗi mắt lưới khi nhìn từ trên xuống, và tất cả các bóng ghép lại thành hình tròn diện tích $\pi$. 2. Cả túi cho $0$, nên phần còn lại cho $-0{,}3$. Nắp và phần còn lại có chung biên là vết cắt, và khi cả hai mũi tên đều chỉ ra ngoài thì hai lối đi dọc vết cắt ngược chiều nhau. 3. Có. Mỗi nửa vòng xoắn lật lối đi của ô cuối một lần, lật hai lần thì lại như cũ. Chiếc thắt lưng này có hai phía và hai mép, nên dùng định lý được.
:::

## Ghi chú lịch sử

**Một năm, hai lần.** Năm 1858, August Möbius nghiên cứu một câu hỏi về các khối có mặt phẳng do Viện Hàn lâm ở Paris nêu ra. Giữa chừng ông gặp những mặt chỉ có một phía. Ông viết về chúng cho Viện, nhưng mãi sau khi ông mất người ta mới tìm thấy bài viết ấy. Cũng trong năm đó, Johann Benedict Listing ở Göttingen tìm ra chính dải này, và hai người không hề biết tới nhau. Listing tìm ra sớm hơn một chút, và cũng là người đầu tiên đem in. Vậy mà nó vẫn mang tên Möbius. Một chữ khác của Listing thì ở lại: trong một bức thư năm 1836, ông gọi môn học mới của mình là "tô pô".

*Nguồn: J. J. O'Connor và E. F. Robertson, "August Ferdinand Möbius" và "Johann Benedict Listing", MacTutor History of Mathematics.*
