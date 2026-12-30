---
title: Giọng nói chỉ biết hai tiếng
form: 2
---

Giọng nói vọng ra từ ống nói hết sức lễ phép, và chỉ biết đúng hai tiếng, "có" và "không". Cô bé Alice hỏi: có sống trong cung điện này không ạ? Có. Sau cửa 3, có nằm trên giường không ạ? Không. Cô hỏi tiếp: thế thì ở đâu ạ? Ống nói im re, vì câu ấy đâu thể trả lời bằng có hay không.

Ông Bernard đặt vali xuống. Còn một cư dân không ai tìm ra thì chưa thể xếp cung điện vào vali được. Thế là mọi người bấm chuông gọi người giữ chìa khóa.

Người giữ chìa khóa tên là Alexander. Ông vắt một cuộn dây thừng qua vai, vì chủ nhật nào ông cũng leo ngọn núi sau cung điện, và hễ mở miệng là ông thích nói thành thơ. Trên thắt lưng ông có ba chiếc chìa khóa. Oliver nhìn ba chiếc chìa khóa, rồi nhìn dọc cái hành lang không có cửa cuối cùng, và kết luận rằng mọi người gọi nhầm người rồi.

![Hình 1. Một giọng nói trả lời mọi câu hỏi bằng có hoặc không, và một người giữ khóa có ba chiếc chìa.](figs/01-vi.svg)

::: {.verse}
**Ba chiếc chìa khóa**

| Trong tường có tiếng ai thưa,
| Hỏi gì cũng đáp, sớm trưa nhiệt tình.
| Hỏi rằng: trong cả nhà mình,
| Ở đâu xin chỉ, lặng thinh không lời.
| Cửa nhiều đếm mấy chẳng vơi,
| Mà ông giữ khóa cả đời có ba.
| "Khu nào cần đến tay ta
| Chỉ vài ba cửa, đâu mà phải lo."
:::

## Ba điều luật của giọng nói

Mỗi câu hỏi nêu ra một tập địa chỉ, rồi hỏi xem địa chỉ của giọng nói có nằm trong tập ấy hay không. Ông Alexander nghe một lúc rồi viết lên tường ba điều luật.

1. Câu nào giọng nói cũng trả lời, hoặc có hoặc không, và với câu hỏi ngược lại thì trả lời ngược lại.
2. Nếu hai câu cùng được trả lời là có thì câu *cả hai cùng một lúc?* cũng được trả lời là có.
3. Nếu một câu được trả lời là có thì mọi câu hỏi rộng hơn cũng thế. Ai ở nửa dưới sợi dây thì tất nhiên ở trên sợi dây.

Một bộ câu trả lời giữ đúng ba điều luật ấy gọi là một **siêu lọc**. Ở Chương 8 ta đã gặp siêu lọc dưới hình một cái sàng, câu hỏi nào cũng phân xử được. Từ ba điều luật suy ra ngay: giọng nói không bao giờ trả lời "có" cho một điều chẳng khớp với ai. Nếu có lần như thế thì theo luật 3, câu nào cũng phải là có, mà luật 1 không cho phép vậy.

![Hình 2. Ba điều luật. Phần màu cam là điều được hỏi đến.](figs/02-vi.svg)

Cư dân nào nói thật cũng là một giọng nói như thế. Nhưng có phải sau giọng nói nào cũng có một cư dân? Đây là một giọng nói không có ai đằng sau. Lấy một sợi dây bị cắt mất hai đầu mút, tức là thiếu hai vạch $0$ và $1$. *Có ở dưới $\frac12$ không?* Có. *Dưới $\frac1{100}$?* Có. *Dưới một phần triệu?* Có, và cứ thế với mọi vạch mà bạn kể ra được. Lấy mười câu bất kỳ trong số ấy thì vẫn có người khớp, đó là một người đứng đủ thấp. Lấy tất cả thì không ai khớp, vì ai đứng trên dây cũng đứng ở một vạch nào đó, mà dưới vạch ấy vẫn còn những vạch khác. Hơn nữa, quanh mỗi vạch đều có một mảnh nhỏ chưa chạm tới đầu dưới của dây, và với mảnh ấy giọng nói đáp là không. Giọng nói này vọng ra từ chỗ ngày trước là đầu dây.

Cái ta cần tìm là thế này. Ta nói các câu trả lời **dồn về** chỗ $x$, hay hội tụ về $x$, nếu mọi tập mở có chứa $x$ đều được trả lời là có. Khi ấy $x$ gọi là một **giới hạn** của giọng nói. Giọng nói trên sợi dây bị cắt không dồn về đâu cả.

## Chuyện ấy thì liên quan gì đến cái vali

Sợi dây bị cắt cũng là sợi dây không compact, và đây không phải chuyện tình cờ. *Một thế giới compact khi và chỉ khi giọng nói nào trong đó cũng dồn về một chỗ.* Vì sao thế, cứ nhìn sợi dây còn đủ hai đầu sau cửa 1 là thấy.

Giả sử trên sợi dây ấy có một giọng nói không dồn về đâu. Thế thì quanh mỗi chỗ đều có một mảnh mở mà giọng nói đáp là không. Sợi dây compact, nên chỉ cần hữu hạn mảnh như vậy đã phủ kín, cứ cho là ba mảnh. Giọng nói bảo *không ở mảnh thứ nhất*, *không ở mảnh thứ hai*, *không ở mảnh thứ ba*. Theo luật 2, giọng nói phải nhận cả ba điều cùng một lúc. Nhưng có ai đứng ngoài cả ba mảnh đâu, mà điều chẳng khớp với ai thì giọng nói không bao giờ nhận. Vậy phải có một chỗ để dồn về.

![Hình 3. Trên: ba mảnh phủ kín sợi dây, nên không giọng nói nào chối được cả ba. Dưới: sợi dây mất hai đầu, và một giọng nói lúc nào cũng ở xa hơn về bên trái.](figs/03-vi.svg)

Ông Bernard thì cần chiều ngược lại. Giả sử có một thế giới được phủ kín bằng những tấm thảm mở, mà hữu hạn tấm thì bao nhiêu cũng không đủ. Ta lập danh sách câu trả lời *không ở trên tấm này*, mỗi tấm thảm một câu. Rút ra hữu hạn câu trong danh sách thì luôn còn người khớp với chúng. Chương 8 đã cho thấy một danh sách như thế bổ sung được thành một giọng nói trọn vẹn. Giọng nói này không đứng trên tấm thảm nào. Nếu các câu trả lời dồn về một chỗ thì chỗ ấy phải nằm trên một tấm thảm, và tấm thảm ấy phải được trả lời là có. Vậy giọng nói này không dồn về đâu hết.

Từ giờ ta khỏi phải ngó đến thảm nữa. Hễ mọi giọng nói trong cung điện đều dồn về một địa chỉ là cung điện vào được vali.

## Chỉ hỏi một cánh cửa

Ông Alexander cầm chiếc chìa thứ nhất và bảo ông sẽ hỏi về cửa 1, ngoài ra không hỏi gì khác.

Ông có quyền làm thế. *Chỗ sau cửa 1 có nằm giữa $0$ và $\frac12$ không?* vẫn là một câu hỏi về cả địa chỉ, dù chỉ nhìn vào một dòng. Vậy riêng các câu trả lời về cửa 1 cũng giữ đúng ba điều luật, và làm thành một giọng nói trong phòng 1.

| Câu hỏi ở cửa 1 | Trả lời | Phần còn lại |
|---|---|---|
| từ $0$ đến $\frac12$? | có | $0$ đến $\frac12$ |
| từ $0$ đến $\frac14$? | không | $\frac14$ đến $\frac12$ |
| từ $\frac14$ đến $\frac38$? | không | $\frac38$ đến $\frac12$ |
| từ $\frac38$ đến $\frac7{16}$? | có | $\frac38$ đến $\frac7{16}$ |
| từ $\frac38$ đến $\frac{13}{32}$? | có | $\frac38$ đến $\frac{13}{32}$ |

Mỗi câu hỏi cắt đôi phần còn lại, và các đoạn cứ co dần về một vạch duy nhất, lần này là $\frac25$. Mảnh mở nào quanh $\frac25$ cũng chứa trọn một trong những đoạn ấy, nên theo luật 3 cũng được trả lời là có. Giọng nói dồn về $\frac25$.

![Hình 4. Năm câu hỏi sau cửa 1. Đoạn màu cam là phần còn lại, và đoạn ấy co dần về vạch hai phần năm.](figs/04-vi.svg)

Alice bèn hỏi: vậy có phải đang đứng đúng ở $\frac25$ không ạ? Giọng nói đáp là không. Chẳng ai ngờ, nhưng cũng chẳng có luật nào cấm. Một giọng nói có thể gần một vạch hơn mọi khoảng cách mà vẫn không đứng ở đó. Thứ ta tìm được theo cách này là chỗ mà mọi câu trả lời cùng chỉ về, chưa chắc đã là địa chỉ của người đang nói.

Sau những cửa khác, không phải lúc nào cũng cắt đôi được. Mặt một quả bóng thì biết nửa nào là nửa đầu? Nhưng phòng nào cũng compact, và theo lý lẽ với ba mảnh vừa rồi thì phòng nào cũng có một chỗ để dồn về. Ông Alexander ghi hết vào sổ nhà, mỗi cửa một dòng.

| Cửa | Căn phòng | Các câu trả lời dồn về |
|---:|---|---|
| 1 | một sợi dây | vạch $\frac25$ |
| 2 | mép chiếc bàn tròn | hướng sáu giờ |
| 3 | một cái ghế và một cái giường | cái ghế |
| 4 | mặt quả bóng | điểm thấp nhất |
| 5 | một sợi dây | đầu $1$ |

## Vì sao ba chiếc chìa là đủ

Lấy ở mỗi phòng một chỗ thì được một địa chỉ. Vậy sổ nhà bây giờ có một địa chỉ: $x=(\frac25,\text{sáu giờ},\text{ghế},\text{điểm thấp nhất},1,\dots)$. Trong cả cung điện, giọng nói có dồn về $x$ không? Oliver không tin. Dòng nào cũng được tìm riêng lẻ, mà có vô hạn dòng, trong khi chưa ai hỏi một câu nào về tất cả các cửa cùng một lúc.

Thì cũng chẳng ai phải hỏi. Hãy lấy một khu bất kỳ quanh $x$, đúng kiểu bác đưa thư vẽ, chẳng hạn: *ở cửa 1 nằm giữa $0{,}35$ và $0{,}45$, ở cửa 3 trên ghế, ở cửa 7 trong mảnh mở này quanh $x_7$, còn ở mọi cửa khác đâu cũng được.* Sau cửa 1 giọng nói dồn về $\frac25$, nên phần thứ nhất được trả lời là có. Sau cửa 3 giọng nói dồn về cái ghế, nên phần thứ hai cũng có, và phần thứ ba cũng có vì lẽ tương tự. Theo luật 2, hai phần đầu gộp lại được trả lời là có. Dùng luật 2 lần nữa thì cả ba phần gộp lại cũng có. Các cửa còn lại không đòi gì. Vậy cả khu được trả lời là có.

![Hình 5. Khu này hỏi ở cửa 1, 3 và 7. Ba lần có gộp lại thành một lần có cho cả khu.](figs/05-vi.svg)

Tập mở nào quanh $x$ cũng chứa một khu quanh $x$, nên theo luật 3 cũng được trả lời là có. Thế nghĩa là giọng nói dồn về $x$. Giọng nói nào cũng vậy, nên cung điện compact. Đó là toàn bộ **chứng minh định lý Tychonoff**. Tất nhiên có khu nêu tên cả nghìn cửa. Khi ấy ông Alexander phải quay về lấy thêm chìa và dùng luật 2 rất nhiều lần. Nhưng không khu nào bắt ông đem theo vô hạn chiếc chìa.

## Ngọn đèn đi xa dần

Trên bản thiết kế của Oliver, một khu được phép hỏi ở tất cả các cửa cùng một lúc, và bước cuối cùng gãy đúng ở đây. Ta trở lại tòa cung điện mà mỗi phòng chỉ có một ngọn đèn. Một tối nọ, có người cầm ngọn đèn duy nhất đang cháy đi dọc hành lang. Đèn ở sau cửa 1, rồi sau cửa 2, rồi sau cửa 3, và không bao giờ quay lại. Mỗi lúc trên đường đi, cả cung điện ứng với một địa chỉ có đúng một đèn sáng.

Ta lấy một giọng nói đáp "có" cho mọi điều đúng kể từ một lúc nào đó trở đi. (Những câu còn bỏ ngỏ thì Chương 8 đã chỉ cách bổ sung cho trọn.) *Cửa 1 tắt chưa?* Rồi, đèn đã đi qua. *Cửa 100 tắt chưa?* Rồi, về sau thì tắt. Hỏi cửa nào cũng được đáp là tắt. *Vậy mọi cửa đều tắt?* Không, vì lúc nào cũng có một ngọn đang cháy. Vậy là giọng nói nhận vô hạn điều, rồi chối khi gộp tất cả lại, mà không phạm luật nào. Luật 2 chỉ nói về từng đôi câu, nhờ thế nói được về ba câu, về một nghìn câu, chứ không nói gì về vô hạn câu.

![Hình 6. Ngọn đèn đi dọc hành lang. Dưới mỗi cửa, từ một hàng nào đó trở đi thì toàn đèn tắt, nhưng không hàng nào tắt hết.](figs/06-vi.svg)

| | Bản của bác đưa thư | Bản của Oliver |
|---|---|---|
| Sau mỗi cửa, giọng nói dồn về | "tắt" | "tắt" |
| Địa chỉ duy nhất phải xét | người ngủ $0000\dots$ | người ngủ $0000\dots$ |
| Những khu nhỏ nhất quanh địa chỉ ấy | cửa 1 đến cửa $n$ tắt, còn lại tùy ý | chỉ một mình người ngủ |
| Giọng nói có nhận những khu ấy không? | có, với mọi $n$ | không |
| Vậy giọng nói dồn về | người ngủ | không đâu cả |

Trên bản của Oliver, giọng nói có giới hạn trong từng phòng mà không có giới hạn trong cung điện, nên cung điện ấy không compact. Đến đây ta lại thấy hai chữ "hữu hạn" trong luật của bác đưa thư được việc đến thế nào.

## Căn phòng đầy sương mù

Một giọng nói có thể dồn về hai chỗ cùng lúc không? Nếu hai chỗ ấy có hai mảnh mở không chạm nhau thì không thể, vì giọng nói sẽ phải nhận cả hai mảnh, mà chẳng ai ở trong cả hai. Một thế giới mà hai chỗ nào cũng tách được ra như thế gọi là không gian Hausdorff. Nếu mọi căn phòng đều Hausdorff thì mỗi dòng trong sổ nhà chỉ có đúng một cách ghi. Khi ấy cả cung điện cũng Hausdorff. Hai cư dân khác nhau thì khác nhau ở ít nhất một cửa, và chỉ một cửa ấy là đủ để tách họ ra.

Nhưng trong cung điện có một căn phòng đầy sương mù. Trong phòng có hai chiếc ghế bành, và sương dày đến mức không tập mở nào phân biệt được ghế này với ghế kia. Danh sách đầy đủ các tập mở của phòng chỉ có hai mục: tập rỗng, và cả căn phòng.

![Hình 7. Bên trái, hai chỗ có hai mảnh mở không chạm nhau. Bên phải, tập mở duy nhất chứa một chiếc ghế là cả căn phòng.](figs/07-vi.svg)

Phòng sương mù vẫn compact, vì chỉ có hai tập mở. Tập mở duy nhất quanh chiếc ghế bên trái là cả căn phòng, và tập ấy được trả lời là có. Chiếc ghế bên phải cũng vậy. Vậy giọng nói nào cũng dồn về cả hai chiếc ghế, và ông Alexander muốn ghi ghế nào vào sổ cũng được. Ghi ghế nào thì chứng minh vẫn trôi chảy, có điều phải ghi một ghế.

Thế là chứng minh này có hai lần phải nhờ đến một bàn tay tự do. Một lần để bổ sung danh sách câu trả lời thành một giọng nói trọn vẹn, và một lần để chọn mục ghi vào sổ ở những dòng có nhiều cách ghi. Với một phòng sương mù, ông Alexander chỉ việc nói "ghế trái".

## Con đường đã đi

![Hình 8. Các bước của chứng minh.](figs/08-vi.svg)

::: {.verse}
**Cuốn sổ nhà**

| Thoạt đầu hỏi cửa một thôi,
| Xong đâu đấy lại sang ngồi cửa hai.
| Cửa nào hỏi ngắn hỏi dài
| Cũng tìm ra chỗ, ghi vài nét nhanh.
| Ghép thành địa chỉ rành rành,
| Khu nào gọi đến, loanh quanh mấy phòng.
| Mỗi phòng một tiếng "có" xong,
| Cả khu là "có", khỏi mong thêm gì.
:::

Ông Alexander gấp sổ lại, và đến lúc ấy ông mới để ý thấy một hành lang phụ. Hành lang này cũng không có cửa cuối cùng, và dưới khe mỗi cánh cửa đều có sương mù luồn ra. Trước vô hạn phòng sương mù thì ai chọn cho hết?

## Bí mật toán học

> **Phép thử.** Siêu lọc $\mathcal U$ trên $X$ hội tụ về $x$ nếu mọi lân cận của $x$ đều thuộc $\mathcal U$. Một không gian là compact khi và chỉ khi mọi siêu lọc trên đó đều hội tụ.
>
> **Hội tụ trong một tích.** Gọi $p_i:\prod_jX_j\to X_i$ là các phép chiếu. Trong tô pô tích, $\mathcal U\to x$ khi và chỉ khi $p_i(\mathcal U)\to x_i$ với mọi $i$.
>
> **Chứng minh định lý Tychonoff.** Cho $\mathcal U$ là một siêu lọc trên $\prod_iX_i$. Mỗi $p_i(\mathcal U)$ là một siêu lọc trên không gian compact $X_i$ nên có giới hạn. Với mỗi $i$, chọn một giới hạn $x_i$. Khi đó $\mathcal U\to x=(x_i)$.
>
> **Hausdorff.** Tích của các không gian Hausdorff là không gian Hausdorff, và trong đó mỗi siêu lọc có nhiều nhất một giới hạn.

Chữ $\mathcal U$ chỉ họ mọi tập được giọng nói trả lời là có. Phép chiếu $p_i$ đọc dòng $i$ của một địa chỉ, và $p_i(\mathcal U)$ gồm những tập $A\subseteq X_i$ mà câu *dòng $i$ có thuộc $A$ không?* được trả lời là có. Mũi tên $\to$ đọc là "hội tụ về". Chứng minh dùng tiên đề chọn hai lần: để có đủ siêu lọc, và để chọn các giới hạn $x_i$. Nếu các phòng đều Hausdorff thì không cần lần chọn thứ hai. Với tô pô hộp, mệnh đề về hội tụ trong một tích là sai.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Siêu lọc | Giọng nói đáp có hoặc không cho mọi câu và giữ ba điều luật | Thử tính compact mà không phải nhìn đến các phủ |
| Giới hạn | Cái vạch mà các câu trả lời dồn về | Tìm ra một chỗ, dù người nói chưa chắc đứng ở đó |
| Phép chiếu | Chỉ hỏi về cửa 1 | Chia một bài khó thành mỗi phòng một bài dễ |
| Chứng minh Tychonoff | Ba chiếc chìa khóa, ba lần đáp có | Thấy vì sao tập mở cơ sở chỉ được nêu hữu hạn cửa |
| Hausdorff | Sổ nhà mỗi dòng một cách ghi, hoặc sương mù | Biết khi nào giới hạn là duy nhất, khi nào phải chọn |

## Thử nghĩ xem

1. Một giọng nói trong phòng 1 dồn về $\frac25$. Giọng nói ấy trả lời thế nào cho câu *nằm giữa $0{,}39$ và $0{,}41$ không?* Còn câu *đúng ở $\frac25$ không?* thì có thể trả lời thế nào?
2. Trong cung điện toàn đèn, một giọng nói bảo: cửa $n$ sáng nếu $n$ chẵn, tắt nếu $n$ lẻ. Theo bản của bác đưa thư thì giọng nói dồn về địa chỉ nào? Giọng nói có nhất thiết là chính cư dân ấy không?
3. Sau cửa 1 và cửa 2 là hai phòng sương mù, mỗi phòng hai ghế bành, còn sau mọi cửa khác là đèn. Với một giọng nói, ông Alexander có thể ghi vào sổ bao nhiêu địa chỉ khác nhau?

::: {.answers}
**Lời giải.** 1. Trả lời là có, vì đó là một mảnh mở quanh $\frac25$. Với câu *đúng ở $\frac25$ không?* thì có hay không đều được, vì một vạch đứng riêng trên sợi dây không phải là tập mở.

2. Về địa chỉ $0101010\dots$ Không nhất thiết là cư dân ấy. Giọng nói có thể nhận từng cửa một rồi chối khi gộp tất cả lại, như giọng nói của ngọn đèn đi xa dần.

3. Bốn. Ở mỗi cửa có sương mù có hai cách ghi, và $2\cdot2=4$. Ở phòng có đèn thì không phải chọn gì, vì giọng nói hoặc bảo "tắt" hoặc bảo "sáng", mà đó là hai tập mở không chạm nhau.
:::

## Ghi chú lịch sử

**Một dụng cụ để thay cho dãy.** Người đưa giọng nói của truyện này vào toán học là Henri Cartan, năm 1937, trong hai bài báo ngắn có tên "Théorie des filtres" và "Filtres et ultrafiltres". Ông mở đầu bài thứ nhất bằng nhận xét rằng các dãy đã giúp ích cho tô pô, nhưng dùng chúng để nghiên cứu những không gian tổng quát thì không hợp, và ông muốn chỉ ra dụng cụ sẽ phải thay cho chúng. Cuốn tô pô đại cương của Bourbaki là cuốn đầu tiên dùng bộ lọc một cách trọn vẹn. Một dãy phải đi trong cung điện từng bước một. Một siêu lọc thì trả lời câu hỏi của mọi cánh cửa, nên muốn hỏi riêng cửa nào cũng được.

*Nguồn: Stijn Vermeeren, "Sequences and nets in topology", arXiv:1006.4472.*

**Người giữ chìa khóa có một người trùng tên.** James Waddell Alexander (1888 đến 1971) là nhà tô pô học người Mỹ, được biết đến nhiều nhất nhờ một đa thức giúp phân biệt các nút thắt. Từ năm 1933 đến năm 1951 ông là thành viên Viện Nghiên cứu Cao cấp ở Princeton, và chưa bao giờ nhận lương ở đó, vì ông giàu và không cần đến. Đồng nghiệp nhớ mãi rằng ông rất thích thơ limerick, loại thơ vui năm câu của người Anh, và mê leo núi. Người giữ khóa trong truyện mượn của ông cái tên, cuộn dây thừng và tật nói thành thơ, còn lại đều là bịa. Một bổ đề của ông Alexander có thật sẽ xuất hiện ở truyện sau, trên một mảnh giấy.

*Nguồn: MacTutor History of Mathematics, "James Waddell Alexander".*
