---
title: Buổi tối cuối cùng ở hội quán
form: 2
quote: "Nó ở đâu thì tớ trả lời đủ năm lần rồi. Giờ cậu nói tớ nghe nó là cái gì đi."
by: "Oliver, đang giúp làm thí nghiệm"
---

Buổi tối cuối cùng của mùa đông, bà thư ký ra sảnh đếm móc treo chìa khóa. Móc nào cũng trống, tức là hội viên nào cũng còn giữ chìa khóa của mình, và chưa ai tới nơi. Thế là được một mùa đông ra trò.

Ngoài sảnh ba lô đã xếp thành hàng. Trong bếp, họa sĩ Victor đem trả chiếc rây ông mượn, và chiếc rây ấy từ nay xanh mãi mãi. Ông Moore hong cuốn nhật ký trên bếp lò. "Trang $(40,40)$ rơi vào nồi súp rồi," ông nói, "nhưng sau nó còn vô khối trang."

Oliver đã đeo tạp dề. Trước mặt cậu là ba viên đá, một tờ giấy viết thư và một cây bút chì. Cậu bảo cậu không nghe thêm chuyện nào nữa, chừng nào chưa được tự tay làm một việc gì với chúng. Những trò cậu và cô bé Alice bày ra tối hôm ấy chỉ cần có bấy nhiêu. Bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: nêu một trang

Bạn cần giấy kẻ ô và một người thích cãi. Mỗi ô là một trang nhật ký. Trang $(m,n)$ nằm ở hàng $m$, đếm từ dưới lên, và là ô thứ $n$ của hàng ấy. Một trang đứng sau một trang khác nếu cả hai số của nó đều không nhỏ hơn. Vậy các trang đứng sau nằm ở phía trên và bên phải. Ba hội viên để lại nhật ký trên bàn. Mỗi trang chỉ ghi một điều: lúc ấy người viết còn cách đích bao xa.

| Nhật ký | Khoảng cách ở trang $(m,n)$ | Ở trang $(2,3)$ |
|---|---|---|
| A, của ông Moore | $\frac1m+\frac1n$ | $\frac56$ |
| B, của ông anh họ | hiệu của $\frac1m$ và $\frac1n$, lấy số lớn trừ số nhỏ | $\frac16$ |
| C, của một hội viên vui tính | $\frac m{m+n}$ | $\frac25$ |

Bây giờ chọn một cuốn nhật ký và một cái vòng quanh đích, bán kính $\frac12$, $\frac15$ hoặc $\frac1{10}$. Một trang ở trong vòng nếu khoảng cách ghi trên đó nhỏ hơn bán kính. Bạn phải nêu một trang mà kể từ đó, *mọi* trang đứng sau đều ở trong vòng, hoặc nói rằng không có trang nào như thế. Người kia đi tìm một trang đứng sau mà lại ở ngoài vòng. Tìm được thì bạn thua ván này. Không tìm được thì bạn thử xem có thể nêu những số nhỏ hơn không.

Trước khi chơi, hãy nhìn trang đầu tiên của nhật ký B. Khoảng cách ở đó là $0$, tức là ông anh họ đã ở đúng đích ngay từ trang đầu. Bạn có định nêu trang này không?

::: {.play #later-pages}
![Hình 1. Nhật ký B và vòng bán kính 1/5. Các trang màu cam ở trong vòng. Có người vừa nêu trang (4, 4), và khung vẽ quanh những trang đứng sau nó. Trong khung có trang (4, 20). Khoảng cách ở đó bằng 1/5 chứ không nhỏ hơn, nên trang này ở ngoài vòng.](figs/01-vi.svg)

Trên giấy: vẽ một bản đồ $25$ hàng, mỗi hàng $25$ trang, rồi để người kia cãi. Cuốn nhật ký không dừng ở mép giấy, nên người kia được nêu cả những trang như $(9,90)$, khi ấy phải tính khoảng cách. Với nhật ký A chỉ cần thử chính trang được nêu, vì mọi trang đứng sau đều gần đích hơn. Với nhật ký B hãy thử những trang nằm thật xa về bên phải và thật xa lên phía trên. Với nhật ký C hãy giữ nguyên $n$ và cho $m$ lớn dần. Ba cuốn nhật ký, ba cái vòng, cả thảy chín ván.
:::

Chơi xong hãy đọc tiếp. Trang nào dưới đây cũng thắng, và không trang nào có tổng $m+n$ nhỏ hơn mà thắng được. Với nhật ký A còn những trang khác có cùng tổng ấy, chẳng hạn $(5,4)$ cho vòng $\frac12$ và $(9,12)$ cho vòng $\frac15$.

| Nhật ký | Vòng $\frac12$ | Vòng $\frac15$ | Vòng $\frac1{10}$ |
|---|---|---|---|
| A | $(4,5)$ | $(10,11)$ | $(20,21)$ |
| B | $(2,2)$ | $(5,5)$ | $(10,10)$ |
| C | không có | không có | không có |

Trong nhật ký B, trang đầu tiên chẳng giúp được gì. Trang $(1,2)$ đứng sau nó, mà khoảng cách ở đó là $\frac12$. Trên cả đường chéo, khoảng cách đều bằng $0$. Nhưng chỉ nên nêu một trang khi mọi trang đứng sau đều ở trong vòng, mà chuyện ấy tùy ở số nhỏ hơn trong hai số của nó. Nếu số ấy là $5$ thì từ đó đi tiếp hướng nào, khoảng cách cũng nhỏ hơn $\frac15$.

Người viết nhật ký C chỉ đọc theo hàng ngang. Hàng thứ nhất là $\frac12,\frac13,\frac14,\ldots$, dần về $0$. Hàng thứ hai cũng vậy, hàng nào cũng vậy, bảo sao ông ta chẳng vui. Nhưng bạn nêu trang nào thì từ đó cũng có thể đi thẳng lên cho đến khi $m$ lớn hơn $n$, và khi ấy khoảng cách lớn hơn $\frac12$. Mọi hàng đều dẫn tới đích, riêng cuốn nhật ký thì không.

![Hình 2. Ba cuốn nhật ký và vòng bán kính 1/5. Trang màu cam ở trong vòng. Ở A và B, khung bắt đầu từ một trang thắng, và bên trong toàn màu cam. Ở C không có khung nào như thế.](figs/02-vi.svg)

### Thí nghiệm thứ hai: người bạn hỏi gì cũng đáp

Bạn cần một tờ giấy viết thư, một cây bút chì và một người bạn. Tờ giấy rộng $29{,}7$ xăng-ti-mét, cao $21$ xăng-ti-mét. Đừng nói trước cho người bạn biết đây là trò gì.

1. Kẻ hai đường chia tờ giấy thành bốn phần bằng nhau. Hỏi: nó nằm ở phần nào?
2. Nếu bạn mình hỏi "nó" là cái gì, hãy bảo rằng cái gì cũng được, cứ trả lời đi.
3. Chia phần vừa được chọn thành bốn, rồi hỏi nữa. Cứ thế cho đến khi có đủ năm câu trả lời.
4. Đo mảnh cuối cùng.

Mảnh ấy rộng $0{,}93$ xăng-ti-mét, cao $0{,}66$ xăng-ti-mét, một hạt đậu là che kín. Năm câu trả lời đã chọn ra một trong $1024$ mảnh. Giờ hãy hỏi người bạn xem nãy giờ đó là điểm nào. Tất nhiên chẳng có điểm nào cả.

Lạ là ở chỗ ấy. Nếu trò chơi kéo dài mãi, những câu trả lời sẽ ghim đúng một điểm trên tờ giấy, dù trong đầu chẳng ai có điểm nào. Lần này Oliver là người trả lời, mà Oliver thì lười. Cậu cứ luân phiên "trên bên trái", "dưới bên phải", "trên bên trái", "dưới bên phải". Lấy thước đo là tìm ra điểm của cậu: cách mép trái $9{,}9$ xăng-ti-mét, cách mép trên $7{,}0$ xăng-ti-mét. Đúng một phần ba chiều rộng và một phần ba chiều cao. Oliver thề rằng cậu chưa hề nghĩ đến một phần ba nào.

![Hình 3. Năm câu trả lời của Oliver. Các mảnh thu nhỏ dần về điểm cách mép trái một phần ba và cách mép trên một phần ba. Mảnh còn lại sau bốn câu được vẽ to hơn ở phía dưới bên phải.](figs/03-vi.svg)

Sao lại là một phần ba? Sau hai câu trả lời, mảnh giấy còn lại là bản thu nhỏ của cả tờ, mỗi chiều nhỏ đi bốn lần, và nó bắt đầu cách mép trái một phần tư. Vậy từ mép trái đến điểm ấy là $\frac14+\frac1{16}+\frac1{64}+\cdots$ của chiều rộng. Nhân tổng này với bốn thì được $1+\frac14+\frac1{16}+\cdots$, tức là đúng tổng ấy thêm $1$. Vậy ba lần tổng là $1$, và tổng bằng $\frac13$.

Chiếc rây dứt khoát là một người bạn như thế. Hỏi câu nào về các tập hợp điểm nó cũng trả lời, và không bao giờ nói trước quên sau. Trên tờ giấy này, những câu trả lời của nó bao giờ cũng dẫn tới một điểm, vì tờ giấy là compact, như hình vuông trong truyện trước. Bây giờ lấy cây kim, châm thủng đúng điểm của Oliver. Cậu vẫn trả lời được y như trước, và mảnh nào cũng còn giấy. Nhưng nơi chúng dẫn tới là một cái lỗ. (Hãy cất tờ giấy thủng ấy đi, có một câu đố cần đến nó.)

### Thí nghiệm thứ ba: bảy chiếc rây

Bạn cần ba viên đá $a,b,c$ và tám mẩu giấy. Trên mỗi mẩu viết một trong tám tập hợp các viên đá: một mẩu trống, ba mẩu có một viên, ba mẩu có hai viên, và một mẩu có cả ba. Lấy một chiếc đĩa làm rây. Bỏ vài mẩu giấy vào đĩa rồi thử ba luật.

1. Mẩu $\{a,b,c\}$ nằm trong đĩa, mẩu trống thì không.
2. Đĩa có hai mẩu nào thì phải có cả mẩu ghi những viên chung của hai mẩu ấy.
3. Đĩa có mẩu nào thì phải có mọi mẩu chứa tất cả các viên của mẩu ấy.

Có $256$ cách bỏ giấy vào đĩa. Chỉ bảy cách qua được cả ba luật. Hãy tìm đủ bảy. Trong đó có ba chiếc rây dứt khoát: giữa một tập và phần bên ngoài tập ấy, chúng luôn giữ đúng một. Oliver bắt đầu bằng những mẩu có từ hai viên trở lên, vì trông rộng rãi. Luật thứ hai sẽ nói gì với cậu?

::: {.play #seven-sieves}
![Hình 4. Tám mẩu giấy. Hai mẩu đang nằm trong rây, và đây là một trong bảy chiếc cần tìm. Sáu chỗ trống bên dưới đang chờ những chiếc còn lại.](figs/04-vi.svg)

Trên giấy: bày các mẩu giấy như trong hình, và ghi lại những chiếc rây đã tìm được. Nếu có luật bị phạm, hãy thêm mẩu còn thiếu hoặc lấy bớt một mẩu ra, rồi thử lại. Khi đã có bốn chiếc, hãy nhìn mẩu nhỏ nhất trong từng chiếc.
:::

Luật thứ hai bảo Oliver rằng $\{a,b\}$ và $\{b,c\}$ chỉ có chung viên $b$, mà mẩu $\{b\}$ thì chưa có. Nếu cậu thêm nó, rồi cũng vì lẽ ấy thêm $\{a\}$ và $\{c\}$, thì $\{a\}$ và $\{b\}$ chẳng có viên nào chung, và mẩu trống phải vào theo. Thế là hỏng chiếc rây.

Bảy chiếc rây có bảy mẩu nhỏ nhất khác nhau, và trừ mẩu trống ra, mẩu nào cũng đến lượt. Mẩu nhỏ nhất là $\{a,b,c\}$ thì rây giữ một mẩu, là một cặp thì rây giữ hai mẩu, là một viên đá thì rây giữ bốn mẩu. Ba chiếc sau cùng là ba chiếc dứt khoát. Vậy chẳng cần thử hết $256$ cái đĩa. Chọn xong mẩu nhỏ nhất là mọi thứ còn lại tự theo.

## Câu đố

1. Bây giờ có bốn viên đá $a,b,c,d$. Có bao nhiêu chiếc rây? Bao nhiêu chiếc giữ $\{a,b\}$, và trong số đó mấy chiếc dứt khoát?
2. Dưới đây là ba họ tập hợp các số $1,2,3,\ldots$ Họ nào là bộ lọc? (a) Mọi tập có số $7$. (b) Mọi tập vô hạn. (c) Mọi tập chỉ thiếu hữu hạn số chẵn, còn số lẻ thiếu bao nhiêu cũng được.
3. Oliver muốn chữ "sau" đơn giản hơn: trang $(p,q)$ đứng sau trang $(m,n)$ nếu $p+q$ ít nhất bằng $m+n$. Ba luật của số trang có còn đúng không? Nhật ký A có còn dẫn tới đích không?
4. Một cuốn sách có các trang mang số $1,2,3,\ldots$, và một trang đứng sau một trang khác nếu số của nó là bội của số kia. Trang nào đứng sau cả trang $4$ lẫn trang $6$? Trang chẵn ghi số $1$, trang lẻ ghi số $0$. Cuốn sách này có hội tụ không?
5. Bây giờ coi những số ghi trong nhật ký C là các chỗ trên đường thẳng, từ $0$ đến $1$. Đọc như vậy thì nó không có giới hạn. Hãy chép lại các trang của nó theo một cách để bản chép đi tới $\frac12$, và theo một cách khác để bản chép đi tới $\frac13$. Nhật ký C có những điểm tụ nào?
6. Trên một đường thẳng có hai viên đường, ở $0$ và ở $1$. Một chiếc rây giữ những tập nào chứa cả một vòng quanh $0$ lẫn một vòng quanh $1$. Nó có giới hạn không? Có điểm tụ không? Một chiếc rây dứt khoát giữ hết những tập ấy thì có thể đi tới đâu?
7. Lấy tờ giấy có lỗ kim. Hãy dùng những chiếc rây để chứng tỏ tờ giấy ấy không compact. Bạn đã cần đến chiếc tủ kính ở chỗ nào?
8. Một chiếc rây dứt khoát, tự do, đặt trên các số $1,2,3,\ldots$ Cho mỗi số lẻ mang dấu $-1$, mỗi số chẵn mang dấu $+1$. Chiếc rây đi tới dấu nào? Nếu mỗi số lại mang dấu của số liền sau nó thì sao?

![Hình 5. Cho câu 4: vài trang của cuốn sách. Mũi tên đi từ một trang tới một trang đứng sau nó.](figs/05-vi.svg)

::: {.answers}
**Lời giải.**

1. Với hữu hạn viên đá, một chiếc rây được định bởi tập nhỏ nhất của nó, và tập này không rỗng. Bốn viên đá có $16$ tập hợp, vậy có $15$ chiếc rây. Tập $\{a,b\}$ được giữ khi tập nhỏ nhất nằm trong nó, tức là $\{a\}$, $\{b\}$ hoặc $\{a,b\}$. Vậy có ba chiếc, và hai chiếc đầu là dứt khoát.
2. (a) là bộ lọc, lại còn dứt khoát, xây trên số $7$. (b) thì không: tập các số chẵn và tập các số lẻ đều vô hạn, mà phần chung thì rỗng. (c) là bộ lọc. Hai tập mà mỗi tập chỉ thiếu hữu hạn số chẵn thì phần chung cũng chỉ thiếu hữu hạn số chẵn.
3. Cả ba luật đều đúng, và bây giờ hai trang nào cũng so được với nhau. Nhưng trang $(1,99)$ đứng sau trang $(20,20)$, mà khoảng cách ở đó lớn hơn $1$. Sau trang nào cũng có một trang như vậy, nên cuốn nhật ký không còn dẫn tới đích. Nhật ký dẫn về đâu là do cả chữ "sau", chứ không riêng những gì ghi trong đó.
4. Trang $12$ đứng sau cả hai, và mọi bội của $12$ cũng thế. Kể từ trang $2$ thì toàn trang chẵn, vì bội của $2$ là số chẵn. Vậy cuốn sách hội tụ đến $1$. Theo thứ tự thông thường thì nó không có giới hạn.
5. Chép các trang $(1,1),(2,2),(3,3),\ldots$ thì trang nào cũng ghi $\frac12$. Chép $(1,2),(2,4),(3,6),\ldots$ thì trang nào cũng ghi $\frac13$. Trong cả hai bản, cứ chép mãi thì thế nào cũng vượt qua mọi trang cho trước. Làm như vậy thì được mọi phân số giữa $0$ và $1$. Gần mỗi số từ $0$ đến $1$ đều có những phân số ấy, nên mọi số từ $0$ đến $1$, kể cả hai đầu, đều là điểm tụ.
6. Nó không có giới hạn, vì riêng cái vòng nhỏ quanh $0$ thì không được giữ. Nhưng $0$ và $1$ là điểm tụ, vì mọi vòng quanh chúng đều có điểm chung với mọi tập được giữ. Một chiếc rây dứt khoát giữ những tập ấy thì đi tới $0$ hoặc đi tới $1$. Hai vòng nhỏ gộp lại thì được giữ, mà trong hai phần ấy chiếc rây dứt khoát giữ đúng một. Nó không thể giữ vòng quanh $0$ với bán kính này và vòng quanh $1$ với bán kính khác, vì các vòng nhỏ chẳng có gì chung.
7. Lấy mọi hình tròn quanh lỗ kim, bỏ cái lỗ ra. Chúng nằm lồng trong nhau và không hình nào rỗng, nên làm thành một cơ sở bộ lọc. Theo tấm nhãn trên tủ kính, có một chiếc rây dứt khoát giữ hết những hình ấy. Nếu nó đi tới một điểm $q$ của tờ giấy thì nó phải giữ một vòng nhỏ quanh $q$. Nhưng hình tròn quanh lỗ mà đủ nhỏ thì không chạm tới vòng ấy, và phần chung sẽ rỗng. Vậy chiếc rây này không đi tới đâu, và tờ giấy không compact.
8. Nó đi tới $+1$ nếu nó giữ tập các số chẵn, tới $-1$ nếu nó giữ tập các số lẻ. Đúng một trong hai điều xảy ra, nhưng hai chữ "dứt khoát" và "tự do" chưa cho biết là điều nào. Có những chiếc rây tự do thuộc cả hai loại. Nếu mỗi số mang dấu của số liền sau, mọi dấu đều đảo lại, và giới hạn cũng đảo theo. Giới hạn thông thường không hay biết khi ta bỏ đi số hạng đầu tiên. Giới hạn này thì biết.
:::

## Sổ tay của cả chương

Trong lúc mọi người buộc ba lô, Alice chép cả mùa đông vào một trang.

| Truyện | Câu hỏi | Dụng cụ | Làm được gì | Cẩn thận |
|---|---|---|---|---|
| Con kiến | Chuyến đi không bao giờ hết thì dẫn về đâu? | Một dãy, đánh số $1,2,3,\ldots$ | Tìm ra mọi bao đóng, nếu một danh sách lân cận đã đủ | Không dãy thẻ trắng nào tới thẻ đỏ |
| Hai chiếc đồng hồ | Đánh số trang thế nào thì đủ dài? | Lưới, với chữ "sau" cho các trang | Tìm ra bao đóng trong mọi không gian | Có thể còn vô hạn trang ở ngoài |
| Người họa sĩ | Bỏ hết số trang thì còn lại gì? | Bộ lọc, với ba luật | Một luật cho mọi giới hạn | Tập to chưa chắc đã được giữ |
| Hai giá sách | Hai bản báo cáo có nói cùng một điều? | Các đuôi, và những trang (điểm, tập) | Hai bên cho cùng những giới hạn | Số trang cũ không trở lại |
| Chiếc tủ kính | Khi nào chiếc rây đầy? | Siêu lọc | Không gian compact khi và chỉ khi siêu lọc nào cũng hội tụ | Chiếc rây tự do thì không đưa ra xem được |

Bên dưới còn chỗ cho mấy dòng nữa, và họa sĩ Victor cho cô mượn cây bút chì xanh.

::: {.verse}
**Buổi tối cuối cùng**

| Ba lô buộc sẵn bên thềm,
| Nồi khô, bát úp, là đêm cuối mùa.
| Hỏi nhau: tới đích hay chưa?
| Chưa ai, nên vẫn như xưa giữ chìa.
|
| Người ôm cuốn sổ cứng bìa,
| Người theo danh sách, sớm khuya đếm hoài.
| Người cầm rây chẳng hỏi ai
| Đến ngày nào, chỉ hỏi ngoài hay trong.
|
| Có người phủi tấm đệm không,
| Vật kia chưa thấy mà lòng vẫn tin.
| Chúc nhau ngủ giấc bình yên,
| Mùa xuân đã tới kề bên cổng rồi.
:::

Con kiến được cho một hạt đường mang theo. Nó cảm ơn, rồi lên đường đi tới hạt đường ấy.

## Cánh cửa tiếp theo

Sáng sớm có người gõ cửa. Đó là ông Bernard, mũ còn dính tuyết, tới lấy lại chiếc vali da. Trên phương bắc, ông bảo, mùa đông đã hết đâu, và có thứ cần phải xếp vào vali.

Sau lưng ông là một chiếc xe cút kít chất đầy chìa khóa, mà đấy mới chỉ là một góc của cả chùm. Chùm chìa khóa ấy của một cung điện. Mỗi chiếc mở một căn phòng, và có vô hạn căn phòng. Phòng nào cũng chứa một thế giới riêng: phòng này là một đoạn thẳng có đủ hai đầu, phòng kế là một đường tròn, phòng kế nữa là một mặt cầu.

Một thế giới xếp vừa vali của ông Bernard nếu lấy những tấm thảm mở nào phủ kín sàn thì cũng chỉ cần hữu hạn tấm trong đó là đủ. Giáo sư Abel gọi thế giới như vậy là compact. Từng căn phòng của cung điện đều đã qua được phép thử này. Nhưng nay có một người dọn đến ở trong tất cả các phòng cùng một lúc. "Ở mỗi phòng ông ấy có một chỗ," ông Bernard nói, "và tất cả những chỗ ấy gộp lại là địa chỉ của ông ấy." Thế giới cần xếp vào vali là thế giới của tất cả những địa chỉ như thế.

![Hình 6. Cung điện trong tuyết, xe cút kít chở những chiếc chìa khóa đầu tiên, và chiếc vali. Dãy cửa còn kéo dài mãi về bên phải.](figs/06-vi.svg)

Oliver ra sảnh xách chiếc vali vào. Qua một mùa đông nó chẳng lớn thêm chút nào. Alice nhấc một chiếc chìa khóa khỏi xe, chiếc thứ hai lên theo, rồi chiếc thứ ba lại lên theo chiếc thứ hai. Một cung điện có vô hạn căn phòng có còn xếp vừa chiếc vali không?
