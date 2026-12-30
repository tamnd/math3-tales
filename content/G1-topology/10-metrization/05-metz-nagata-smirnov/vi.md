---
title: Tấm bưu thiếp từ thành phố Ẩn Sĩ
form: 2
quote: "Họp thường niên. Không một ai đến dự. Cuộc họp thành công tốt đẹp."
by: "Biên bản, thành phố Ẩn Sĩ"
---

Tấm bưu thiếp không in hình gì, vì người gửi không thích bị ai nhìn. Bưu thiếp gửi từ thành phố Ẩn Sĩ. Ở đó mỗi cư dân sống một mình trong một tập mở, và xưa nay chưa ai gõ cửa nhà ai. Trên các cánh cửa ghi các số từ $0$ đến $1$, không thiếu số nào, mỗi cửa một số. Thành ra ẩn sĩ đông hơn sức chứa của mọi danh sách đánh số, dù danh sách ấy dài đến đâu.

Các ẩn sĩ đặt làm một chiếc thước. Họ muốn biết mình ở cách nhau bao xa, và liệu có thể xa thêm chút nữa không. Để ông Nagata làm được theo bản vẽ của Urysohn, họ gửi kèm mỗi ẩn sĩ một bức tranh. Tranh dựng trong cửa hàng, dựng ngoài sân, dựng dọc cả phố làm kính thiên văn, còn anh bốc vác chở tranh đến thì bỏ mũ, đặt bút xuống. Nhiều tranh đến mức không đánh số nổi thì biết làm thế nào?

## Anh bốc vác xin nghỉ

Chiếc thước Urysohn treo trên tường. Bức tranh nào cũng có số, và số càng lớn thì trọng số càng nhỏ: bức thứ nhất $\frac12$, bức thứ hai $\frac14$, bức thứ ba $\frac18$. Làm được thế là vì thành phố có cơ sở đếm được, tức là một danh sách thảm có đánh số. Thảm là các tập mở, và tập mở nào cũng trải kín được bằng những tấm thảm trong danh sách.

Các ẩn sĩ thì không có danh sách như vậy. Tập $\{x\}$ chỉ gồm một ẩn sĩ $x$ là tập mở, và muốn trải kín tập ấy thì chỉ có cách dùng đúng nó. Vậy ẩn sĩ nào cũng phải có trong danh sách một tấm thảm riêng, mà không danh sách nào đủ chỗ.

::: {.verse}
**Anh bốc vác xin nghỉ**

| "Bức một rồi bức hai,
| Bức nào tôi cũng ký.
| Hàng tranh dẫu rất dài,
| Có số thì chẳng bí.
|
| "Nhưng ẩn sĩ nơi này
| Danh sách nào ghi hết?
| Dù ghi suốt đêm ngày
| Vẫn còn người chưa biết.
|
| "Bút đây xin trả lại,
| Việc này tôi chịu thôi.
| Cho tôi nằm một cái,
| Xin đừng ai gọi tôi."
:::

Thế mà vẫn có một chiếc thước vừa với thành phố này, lại là chiếc đơn giản nhất. Hai nơi khác nhau bất kỳ, thước đều bảo cách nhau $1$. Khi đó quả cầu bán kính $\frac12$ quanh một ẩn sĩ chỉ có mỗi ẩn sĩ ấy, đúng ý ông ta. Vậy bản vẽ của Urysohn đã bỏ sót một thành phố có thước. Oliver muốn vứt luôn bản vẽ. Cô bé Alice thì nghĩ, có khi chỉ cần bỏ việc đánh số.

## Mỗi tầng một trọng số

Trên bức tranh của một ẩn sĩ, nhà ông ta màu đen, mọi nhà khác màu trắng. Mỗi ngôi nhà là một tập mở, nên màu không nhảy bậc ở đâu cả. Ông Nagata thuê một thư viện bỏ trống có các tầng $1,2,3,\dots$ và không có mái, rồi cho treo hết tranh của các ẩn sĩ ở tầng $1$.

Alice chọn hai ẩn sĩ, một ông ở nhà $0{,}3$ và một ông ở nhà $0{,}7$, rồi hỏi những bức nào cho thấy hai nhà ấy khác nhau. Chỉ có đúng hai bức, là tranh của chính hai ông. Trên mọi bức khác, cả hai nhà đều trắng, nên các bức ấy chẳng có gì để nói về hai ông.

![Hình 1. Năm ẩn sĩ và tranh của họ. Mỗi hàng là một bức tranh. Giữa nhà 0,3 và nhà 0,7, chỉ hai hàng cho thấy khác nhau.](figs/01-vi.svg)

Vậy việc gì mỗi bức tranh phải có một trọng số riêng? Cứ cho cả tầng một trọng số, và mỗi tầng chỉ lấy độ lệch *lớn nhất*. Tầng $1$ có trọng số $\frac12$, còn độ lệch lớn nhất giữa hai ẩn sĩ là $1$. Vậy hai ẩn sĩ nào cũng cách nhau $\frac12\cdot1=\frac12$. Chiếc thước lúc nào cũng nói $\frac12$ có cùng các tập mở với chiếc thước lúc nào cũng nói $1$. Lần này bản vẽ đã tự tìm ra chiếc thước của các ẩn sĩ.

## Thư viện chứa thảm

Một thành phố khác phải có gì thì mới làm được như thế? Thảm của thành phố phải xếp cho có nền nếp. Một **tầng** là một họ tập mở hữu hạn địa phương: mỗi nơi đều có một lân cận mà chỉ hữu hạn tấm thảm của tầng ấy lấn vào. Một cơ sở mà các tấm thảm xếp được như thế lên các tầng $1,2,3,\dots$ gọi là **$\sigma$-hữu hạn địa phương**. Ký hiệu $\sigma$ đọc là "xích ma", ý nói cả họ ghép từ những tầng đánh số được. Còn thảm trên cùng một tầng thì không cần đánh số.

| Thành phố | Mỗi tầng xếp gì |
|---|---|
| Thành phố có danh sách thảm đánh số | Tấm thảm thứ $n$ nằm một mình ở tầng $n$, mà một tấm thì chẳng bao giờ chen chúc |
| Thành phố Ẩn Sĩ | Tầng $1$ có mỗi ẩn sĩ một tấm thảm, các tầng trên để trống |
| Phố Dài, nơi số nào cũng có nhà | Tầng $n$ có các tấm thảm từ $\frac{k-1}{2^n}$ đến $\frac{k+1}{2^n}$, với mỗi số nguyên $k$ |

Sao Phố Dài không xếp hết thảm vào một tầng cho đỡ phải leo thang? Ta thử đứng ở nhà $x$. Tập mở nào chứa $x$, dù nhỏ đến đâu, cũng phải chứa một tấm thảm trong cơ sở phủ lên $x$. Mà ở phố này, trong mỗi tấm thảm phủ lên $x$ lại có một tập mở nhỏ hơn nữa quanh $x$, nên lại có một tấm thảm nhỏ hơn phủ lên $x$. Cứ thế không bao giờ hết. Vậy ở $x$ có vô hạn tấm thảm chồng lên nhau, và dồn cả vào một tầng thì cửa nhà nào cũng chen chúc. (Với một ẩn sĩ thì hết ngay, vì không có tập mở nào quanh ông ta nhỏ hơn chính ngôi nhà.)

![Hình 2. Ba tầng đầu của Phố Dài, từ nhà 0 đến nhà 2. Dải màu cam quanh một ngôi nhà chạm nhiều nhất ba tấm thảm ở mỗi tầng. Đầu mút đứt nét không thuộc tấm thảm.](figs/02-vi.svg)

## Từ nhà 0,3 đến nhà 0,4

Giờ giả sử mỗi tấm thảm $B$ có một bức tranh, ta gọi là $f_B$. Bức tranh này trắng ở ngoài tấm thảm, còn ở mọi nơi trên tấm thảm thì không trắng mà xám hoặc đen. Gọi $m_n(x,y)$ là độ lệch sắc độ lớn nhất giữa $x$ và $y$ ở tầng $n$. Lúc nào cũng có độ lệch lớn nhất, vì trong tầng chỉ có hữu hạn tấm thảm phủ lên $x$ hoặc lên $y$, còn trên mọi bức tranh khác thì cả hai nơi đều trắng. Khoảng cách được cộng qua mọi tầng, và trọng số mỗi tầng bằng nửa trọng số tầng dưới:

$$d(x,y)=\tfrac12\,m_1(x,y)+\tfrac14\,m_2(x,y)+\tfrac18\,m_3(x,y)+\cdots$$

Trên Phố Dài, cho mỗi tấm thảm đen ở chính giữa và nhạt đều về hai đầu. Ở tầng $3$, chính giữa các tấm thảm là $0{,}25$, $0{,}375$, $0{,}5$ và cứ thế. Trên hai tấm đầu, nhà $0{,}3$ có sắc độ $0{,}6$ và $0{,}4$, trên tấm thứ ba thì trắng. Còn nhà $0{,}4$ có sắc độ $0$ trên tấm đầu, $0{,}8$ trên tấm thứ hai và $0{,}2$ trên tấm thứ ba. Các độ lệch là $0{,}6$, $0{,}4$ và $0{,}2$, lớn nhất là $0{,}6$.

![Hình 3. Ba bức tranh của tầng 3 vẽ thành đường. Các cột cho biết sắc độ của nhà 0,3 và nhà 0,4. Độ lệch lớn nhất ở bức đầu tiên.](figs/03-vi.svg)

| Tầng | Độ lệch lớn nhất | Trọng số | Góp vào khoảng cách |
|---:|---:|---:|---:|
| 1 | 0,2 | 1/2 | 0,1 |
| 2 | 0,4 | 1/4 | 0,1 |
| 3 | 0,6 | 1/8 | 0,075 |
| 4 | 0,8 | 1/16 | 0,05 |
| 5 | 0,8 | 1/32 | 0,025 |

Năm phần này cộng lại được $0{,}35$. Mọi tầng phía trên gộp lại chỉ nặng $\frac1{32}$. Vậy khoảng cách nằm giữa $0{,}35$ và $0{,}382$.

Chiếc thước này có vừa với thành phố không? Ông Nagata làm hai phép thử quen thuộc. *Trong tập mở $U$, nơi $x$ nào cũng có một quả cầu nằm gọn:* ở một tầng $n$ nào đó có tấm thảm phủ lên $x$ và nằm trong $U$. Tại $x$, bức tranh của tấm thảm này có một sắc độ $c$ lớn hơn $0$, còn ngoài $U$ thì trắng. Vậy nơi nào ở ngoài $U$ cũng cách $x$ ít nhất $\frac c{2^n}$. *Quả cầu nào cũng mở:* các tầng cao nhẹ cân, nên chỉ vài tầng đầu quyết định. Ở mỗi tầng ấy, $x$ có một lân cận mà chỉ hữu hạn tấm thảm lấn vào, còn mọi bức tranh khác của tầng đều trắng trong cả lân cận đó. Vậy ở gần $x$ chỉ có hữu hạn bức tranh không nhảy bậc quyết định, giống như ở chiếc thước Urysohn. Đám đông mà lọt vào thì chính chỗ này sẽ hỏng.

## Tranh lấy ở đâu ra

Vẫn còn thiếu một điều. Ai bảo rằng có một bức tranh trắng ở ngoài tấm thảm $B$ mà trên tấm thảm thì *không chỗ nào* trắng? Họa sĩ Victor đòi hai tập đóng, một tập để tô đen, một tập để chừa trắng.

Ở đây thành phố phải **chính quy**: mỗi nơi riêng lẻ là một tập đóng, và trong mỗi tập mở quanh một nơi đều có một tập mở nhỏ hơn quanh nơi ấy, tính cả mép vẫn còn nằm gọn bên trong. Ở tầng $n$, ta lấy những tấm thảm tính cả mép vẫn nằm trong $B$, rồi gộp chúng lại, kể cả mép. Gọi tập ấy là $A_n$. Với tấm thảm từ $1$ đến $4$ trên Phố Dài thì $A_1$ là đoạn từ $1{,}5$ đến $3{,}5$, $A_2$ là đoạn từ $1{,}25$ đến $3{,}75$, kể cả hai đầu. $A_n$ có phải lúc nào cũng là tập đóng không? Đứng ngoài $A_n$, gần ta chỉ có hữu hạn tấm như thế. Lùi ra khỏi từng tấm một chút, kể cả mép, mà chỉ lùi hữu hạn lần thì quanh ta vẫn còn một tập mở. Vậy $A_n$ là tập đóng. (Phải lùi vô hạn lần thì có khi chẳng còn gì.) Và nơi nào trên $B$ cũng nằm trong một $A_n$ nào đó, vì thành phố chính quy và các tấm thảm làm thành cơ sở.

Giờ với mỗi $n$, Victor vẽ một tờ tranh đen trên $A_n$ và trắng ngoài $B$. Anh chồng các tờ lên nhau với trọng số $\frac12,\frac14,\frac18$, và cứ thế. Ở nơi nào trên $B$ cũng có ít nhất một tờ đen, nên tổng khác $0$. Ở ngoài $B$ thì tờ nào cũng trắng. (Victor chỉ vẽ được như thế trong thành phố chuẩn tắc. Thành phố chính quy có các tầng như trên thì chuẩn tắc, và người ta chứng minh điều đó cũng bằng các tập $A_n$. Bước này ta bỏ qua không kể.)

![Hình 4. Các tờ tranh của Victor cho tấm thảm từ 1 đến 4. Tờ thứ n đen ở đúng những nơi thuộc A_n. Tổng có trọng số trắng ở đúng những nơi ngoài tấm thảm.](figs/04-vi.svg)

## Mũi tên quay ngược lại

Vậy thành phố chính quy có các tầng như thế thì có thước. Nhưng định lý Urysohn cũng đi được chiều này, mà vẫn bỏ sót các ẩn sĩ. Lần này có sót ai không? Ta thử bắt đầu từ một chiếc thước rồi đi tìm các tầng.

Để có tầng $n$, ta lấy mọi quả cầu bán kính $\frac1n$. Chúng phủ kín thành phố, nhưng lại là một đám đông. Theo định lý Stone, thành phố có thước thì paracompact. Vậy có những tập mở mới cũng phủ kín thành phố, mỗi tập nằm trong một quả cầu như thế, và chúng hữu hạn địa phương. Đó là các tấm thảm của tầng $n$. Hai nơi trên cùng một tấm thảm đều cách tâm một quả cầu chưa đến $\frac1n$, nên cách nhau chưa đến $\frac2n$.

Giờ giả sử trong một tập mở, quanh $x$ còn trống $0{,}1$. Ở tầng $21$ có tấm thảm nào đó phủ lên $x$, và vì $\frac2{21}<0{,}1$ nên tấm thảm ấy không ra khỏi tập mở. Chỗ trống hẹp hơn thì ta leo lên tầng cao hơn. Vậy thảm của mọi tầng gộp lại là một cơ sở.

![Hình 5. Tấm thảm V ở tầng n nằm trong một quả cầu bán kính 1/n quanh một nơi y. Vì thế, nếu 2/n nhỏ hơn r thì V không ra khỏi được quả cầu bán kính r quanh x.](figs/05-vi.svg)

Có thước thì thành phố chính quy, điều này ta đã biết nhờ những quả cầu có bán kính bằng nửa khoảng cách. Vậy mũi tên đi được cả hai chiều, và đó là **định lý Nagata và Smirnov**: một thành phố có thước khi và chỉ khi thành phố ấy chính quy và có một cơ sở $\sigma$-hữu hạn địa phương.

## Trước mỗi cửa một chiếc thước

Oliver có một cách rẻ hơn. Cứ phát cho mỗi cư dân một chiếc thước nhỏ, đủ đo quanh cửa nhà mình, rồi đem ghép các thước nhỏ lại.

Ông Nagata chỉ cho cậu xem một con phố có hai nhà cùng mang số $0$. Ta gọi hai nhà là $0$ và $0'$. Ai đến gần nhà này thì cũng đến gần nhà kia. Bỏ một trong hai nhà đi, phần còn lại là Phố Dài với chiếc thước quen thuộc. Vậy trước cửa nhà nào cũng có thước. Nhưng tập mở nào quanh $0$ cũng chạm vào mọi tập mở quanh $0'$, mà hai nơi khác nhau thì không chiếc thước nào chịu như thế.

![Hình 6. Con phố có hai nhà số 0. Tập mở nào quanh nhà này cũng chạm vào mọi tập mở quanh nhà kia.](figs/06-vi.svg)

Nếu thành phố Hausdorff và paracompact thì có thước nhỏ trước mỗi cửa là đủ để có một chiếc thước lớn. Đó là **định lý Smirnov**. Ý của chứng minh là thế này: nhờ các sắc lệnh cứu hỏa, ta chia thành phố thành những vùng hữu hạn địa phương, vùng nào cũng có thước nhỏ, rồi lấy trong các vùng những quả cầu mỗi lúc một nhỏ mà xếp thành các tầng. Hai điều kiện ấy không bỏ được điều nào. Con phố có hai nhà số $0$ thì không Hausdorff. Cũng có thành phố Hausdorff, trước mỗi cửa đều có thước, mà không paracompact, nhưng ở đây ta không dựng nó.

## Hai câu hỏi trên nắp hộp

Tối cuối cùng, Alice kẻ lên nắp chiếc hộp rỗng một cái bảng có hai câu hỏi, và thành phố nào trong chương cũng được xếp vào một ô. Hai viên đá có chung mọi tập mở thì không chính quy, vì ở đó một viên đá riêng lẻ không phải là tập đóng. Phố Mũi Tên chính quy, nhưng không cơ sở nào của phố xếp được lên các tầng như thế, nếu không thì phố đã có thước. Cung điện có mỗi điểm trên mép thước học trò một ngọn đèn cũng vướng đúng chỗ ấy. Ô thứ tư để trống, vì không thành phố nào trong chương trả lời "không" cho cả hai câu.

![Hình 7. Hai câu hỏi xếp chỗ cho các thành phố trong chương. Chỉ ô trên cùng bên trái có thước vừa.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ các ẩn sĩ đến một điều kiện đi được cả hai chiều.](figs/08-vi.svg)

Dưới cái bảng, Alice viết:

::: {.verse}
**Tấm thẻ trên nắp hộp**

| Mỗi tầng một trọng số chung,
| Dù tranh treo kín khắp vùng, không sao.
| Đứng gần một cửa nhà nào,
| Chỉ vài bức xám lọt vào, hiện ra.
| Thảm lồng trong thảm, khắp nhà
| Theo tầng mà xếp, thước ta dựng thành.
| Thước nào đo được rành rành,
| Quả cầu thu nhỏ, xếp quanh từng tầng.
| Mua, xin hỏi đủ hai phần:
| Chính quy hay chẳng, có tầng hay không?
:::

Oliver bỏ bản vẽ vào hộp. Cậu gạch dòng chữ *Thước dùng cho mọi thế giới* và viết *Thước dùng cho mọi thế giới có thể có thước*. Nhờ cái bảng, người ta còn kiểm tra được đó là những thế giới nào. Ông Nagata bảo cậu chưa thắng cược, vì đã cược là mọi thế giới kia mà. Nhưng cậu cũng chưa thua, vì ba mươi năm nay cửa hàng chưa đóng cửa và cũng không định đóng bây giờ. Thế là ông trả lại chiếc thước học trò.

Trên đường về, Oliver đem thước ra đo ngay. Bước đầu dài một mét, bước sau nửa mét, bước sau nữa một phần tư, vì cậu chưa nỡ rời. Sau mười bước thì gần như không ai thấy cậu nhúc nhích. Bước chân cứ ngắn dần mãi thì cuộc đi dừng ở đâu, và ở chỗ ấy có phải lúc nào cũng có một nơi để dừng?

## Bí mật toán học

> **$\sigma$-hữu hạn địa phương:** họ $\mathcal B$ các tập con của $X$ là $\sigma$-hữu hạn địa phương nếu $\mathcal B=\mathcal B_1\cup\mathcal B_2\cup\mathcal B_3\cup\cdots$ và mỗi $\mathcal B_n$ hữu hạn địa phương.
>
> **Định lý Nagata và Smirnov:** một không gian khả metric khi và chỉ khi nó chính quy và có một cơ sở $\sigma$-hữu hạn địa phương. (Chính quy bao gồm cả điều kiện mỗi điểm là một tập đóng.)
>
> **Chiếc thước:** với mỗi $B\in\mathcal B_n$ lấy một hàm liên tục $f_B\colon X\to[0;\ 1]$ có $f_B(x)>0$ đúng khi $x\in B$, rồi đặt $d(x,y)=\sum_{n=1}^\infty2^{-n}\sup_{B\in\mathcal B_n}|f_B(x)-f_B(y)|$.
>
> **Định lý Bing:** điều trên vẫn đúng nếu đòi thêm ở mỗi tầng, mỗi điểm có một lân cận chỉ cắt nhiều nhất một tập của tầng ấy.
>
> **Định lý Smirnov:** một không gian paracompact Hausdorff khả metric khi và chỉ khi mỗi điểm có một lân cận mở khả metric.

Ở đây $\mathcal B_n$ là tầng $n$, còn $\sup$ là độ lệch lớn nhất (tầng trống thì lấy là $0$). Các vòng của đội cứu hỏa cho ta những tầng dùng được cho định lý Bing, vì trong cùng một vòng, vùng của các đội khác nhau đều cách nhau một quãng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mỗi tầng một trọng số | Tranh treo kín tường, mà trước mỗi cửa chỉ vài bức không trắng | Đo được cả khi không ai đếm nổi số tranh |
| Cơ sở $\sigma$-hữu hạn địa phương | Thư viện chứa thảm, không có mái | Nói chính xác thước cần nền nếp nào |
| Chính quy | Tấm thảm nằm gọn trên tấm thảm, kể cả mép | Có tập đóng cho Victor vẽ tranh |
| Quả cầu bán kính $\frac1n$ | Tầng $21$ cho chỗ trống $0{,}1$ | Từ thước làm ra các tầng |
| Định lý Nagata và Smirnov | Hai câu hỏi trên nắp hộp | Biết một thành phố có thước được hay không |
| Định lý Smirnov | Con phố có hai nhà số $0$ | Biết khi nào ghép thước nhỏ thành thước lớn được |

## Thử nghĩ xem

1. Trên Phố Dài, hãy tính phần góp của hai tầng đầu vào khoảng cách từ nhà $0$ đến nhà $0{,}5$. Ở tầng $1$, chính giữa các tấm thảm là $0$, $0{,}5$, $1$ và cứ thế, ở tầng $2$ là $0$, $0{,}25$, $0{,}5$ và cứ thế.
2. Trong một thành phố chỉ có hữu hạn nơi, mọi tấm thảm đều xếp vừa một tầng. Định lý Nagata và Smirnov nói gì về thành phố ấy?
3. Có người đem mọi tấm thảm $(-n;\ n)$ của Phố Dài, với $n=1,2,3,\dots$, xếp chung vào một tầng. Đó có phải là một tầng như trong truyện không? Còn cách nào xếp các tấm thảm này vào thư viện không?

::: {.answers}
**Lời giải.** 1. Ở tầng $1$, tấm thảm quanh $0$ đen tại $0$ và trắng tại $0{,}5$, nên độ lệch lớn nhất là $1$ và phần góp là $\frac12$. Ở tầng $2$, độ lệch lớn nhất cũng là $1$, và phần góp là $\frac14$. 2. Thành phố ấy có thước khi và chỉ khi thành phố chính quy. Khi đó mỗi nơi riêng lẻ là tập đóng. Chỉ có hữu hạn nơi nên mọi tập đều đóng, và vì vậy mọi tập đều mở. Đây đúng là danh sách duy nhất có thước trong chuyện hộp diêm. 3. Không phải, vì tấm nào cũng phủ lên nhà số $0$. Nhưng ta xếp được mỗi tầng một tấm, tấm $(-n;\ n)$ ở tầng $n$. Các tấm thảm này đánh số được, mà một tấm thì chẳng bao giờ chen chúc.
:::

## Ghi chú lịch sử

**Hai năm, ba lời đáp.** Ba người tìm ra một điều kiện đi được cả hai chiều, và họ làm độc lập với nhau. Jun-iti Nagata công bố đầu tiên, năm 1950, trên tập san của một viện ở Osaka. Hồi ấy tập san này ở châu Âu có lẽ ít người đọc. Năm 1951, chứng minh của Yurii Smirnov ra mắt bằng tiếng Nga, và cũng năm đó chứng minh của R. H. Bing được in trên một tập san Canada. Vì vậy, bài giảng mà ta dựa vào ở đây đề nghị ghi cả ba tên vào tên định lý. Các tầng của Bing vắng hơn các tầng của hai người kia, nên trong truyện này dạng định lý của ông được ghi thành một dòng riêng.

*Nguồn: R. Gardner, "Section 40. The Nagata-Smirnov Metrization Theorem", bài giảng, East Tennessee State University, 2016.*

**Thầy giáo có tên là hai chữ cái.** Cha mẹ đặt tên cho R. H. Bing chỉ bằng hai chữ cái, ngoài ra ông không có tên riêng nào khác. Suốt bốn năm rưỡi ông dạy ở các trường trung học bang Texas. Ông dạy toán, huấn luyện đội bóng bầu dục và dạy cả đánh máy. Mùa hè ông đi học thêm ở đại học, vì giáo viên có bằng cao hơn thì lương cao hơn. Về sau ông thành nhà tô pô. Tạp chí in bài báo về luận án của ông gửi tặng ông năm mươi bản. Đến cuối đời, ông bảo ai thích thì cứ đến lấy, vì ông vẫn còn chừng bốn mươi chín bản. Năm 1951 ông công bố định lý về những chiếc thước. Các tầng trong đó vắng đến mức gần mỗi cánh cửa, mỗi tầng chỉ có nhiều nhất một tấm thảm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "R H Bing", MacTutor.*
